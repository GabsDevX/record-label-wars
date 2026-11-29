"""Bounded metadata and artwork availability probe; no identity approval."""
import argparse
from email.utils import parsedate_to_datetime
import json
import re
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

UA = "RecordLabelWars/0.2 (https://github.com/GabsDevX/record-label-wars)"
MB = "https://musicbrainz.org/ws/2/"
CAA = "https://coverartarchive.org/release/"
ALIASES = {"Jorge Ben Jor": ["Jorge Ben"]}
MAX_RELEASES = 3

def normalize(value):
    # Apostrophes are elisions, not word boundaries; preserve literal titles in reports.
    value = value.translate(str.maketrans("", "", "'’‘ʼ"))
    return " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize(
        "NFKD", value.casefold()).encode("ascii", "ignore").decode()))

def query_title(title):
    return re.sub(r"\s+-\s+(Ao Vivo|Single Version|\d{4} Remaster)$",
                  "", title, flags=re.I)

def quoted(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'

def retry_delay(header, attempt):
    if header:
        try:
            return max(0, float(header))
        except ValueError:
            try:
                return max(0, (parsedate_to_datetime(header) -
                               datetime.now(timezone.utc)).total_seconds())
            except (ValueError, TypeError, OverflowError):
                return 60
    return 5 * (2 ** attempt)

class Client:
    def __init__(self, cache_path=None):
        self.cache_path = Path(cache_path) if cache_path else None
        self.cache = (json.loads(self.cache_path.read_text(encoding="utf-8"))
                      if self.cache_path and self.cache_path.exists() else {})
        self.cooldowns = {}
        self.cooldown_waits = 0
        self.cooldown_budget = 180
        self.deferred_calls = 0
        self.cache_hits = 0
        self.network_attempts = 0
        self.initial_cache_entries = len(self.cache)

    def get(self, url):
        if url in self.cache:
            self.cache_hits += 1
            return self.cache[url]
        host = urlsplit(url).netloc
        remaining = self.cooldowns.get(host, 0) - time.monotonic()
        if remaining > 0:
            if remaining > self.cooldown_budget:
                self.deferred_calls += 1
                return {"status": "ERROR", "error": "HOST_COOLDOWN",
                        "retry_after_seconds": round(remaining, 1)}
            self.cooldown_budget -= remaining
            self.cooldown_waits += 1
            time.sleep(remaining)
        self.cooldowns.pop(host, None)
        for attempt in range(3):
            time.sleep(2.5)
            self.network_attempts += 1
            delay = retry_delay(None, attempt)
            try:
                request = Request(url, headers={"User-Agent": UA,
                                                "Accept": "application/json"})
                with urlopen(request, timeout=20) as response:
                    result = {"status": "OK", "data": json.load(response)}
                break
            except HTTPError as exc:
                result = {"status": "NOT_FOUND" if exc.code == 404 else "ERROR",
                          "error": f"HTTP {exc.code}"}
                if exc.code not in (429, 502, 503, 504):
                    break
                header = exc.headers.get("Retry-After")
                delay = retry_delay(header, attempt)
                if exc.code == 429 and not header:
                    delay = 60
                if delay > 30 or (attempt == 2 and (header or exc.code == 429)):
                    self.cooldowns[host] = time.monotonic() + delay
                    result["retry_after_seconds"] = delay
                    if attempt == 2 or delay > self.cooldown_budget:
                        break
                    self.cooldown_budget -= delay
                    self.cooldown_waits += 1
                    self.cooldowns.pop(host, None)
            except (URLError, TimeoutError, ValueError) as exc:
                result = {"status": "ERROR", "error": type(exc).__name__}
            if attempt < 2:
                time.sleep(delay)
        # Transient errors never enter the reusable cache.
        if result["status"] in ("OK", "NOT_FOUND"):
            self.cache[url] = result
            if self.cache_path:
                self.cache_path.parent.mkdir(parents=True, exist_ok=True)
                temp = self.cache_path.with_suffix(".tmp")
                temp.write_text(json.dumps(self.cache, ensure_ascii=False), encoding="utf-8")
                temp.replace(self.cache_path)
        return result

def artist_matches(recording, names):
    wanted = {normalize(name) for name in names}
    return any(normalize(name) in wanted
               for credit in recording.get("artist-credit", [])
               if isinstance(credit, dict)
               for name in (credit.get("name", ""),
                            credit.get("artist", {}).get("name", "")))

def in_period(date, years):
    year = str(date or "")[:4]
    return year.isdigit() and years[0] <= int(year) <= years[1]

def release_priority(release, team, years=(1971, 1973), allowed_labels=()):
    labels = {normalize(x.get("name", "")) for x in release.get("labels", [])}
    wanted = {normalize(x) for x in allowed_labels}
    label_rank = 0 if labels & wanted else 1 if not labels else 2
    compilation = "Compilation" in release.get("secondary_types", [])
    return (not in_period(release.get("date"), years), label_rank,
            release.get("country") != team, compilation,
            release.get("date") or "9999", release.get("id", ""))

def probe(candidate, client, policy=None):
    policy = policy or {"years": [1971, 1973], "allowed_labels": []}
    years, labels = policy["years"], policy["allowed_labels"]
    names = [candidate["artist"], *ALIASES.get(candidate["artist"], [])]
    title = query_title(candidate["track"])
    # Search syntax is normalized separately from the documentary title.
    title_query = title.translate(str.maketrans({"’": "'", "‘": "'", "ʼ": "'"}))
    query = "recording:" + quoted(title_query) + " AND (" + " OR ".join(
        "artist:" + quoted(name) for name in names) + ")"
    queries = [("general", query), ("period", query +
                f" AND date:[{years[0]}-01-01 TO {years[1]}-12-31]")]
    row = {key: candidate[key] for key in ("track_id", "artist", "track", "team")}
    row.update(review_status="PENDING", recordings=[], artwork_checks=[],
               searches=[], release_checks=[])
    found = {}
    for kind, expression in queries:
        url = MB + "recording?" + urlencode({"query": expression, "fmt": "json", "limit": 10})
        result = client.get(url)
        record = {"kind": kind, "url": url, "status": result["status"]}
        if result["status"] == "OK":
            record["reported_count"] = result["data"].get("count")
            for recording in result["data"].get("recordings", []):
                rid = recording.get("id")
                if not rid:
                    continue
                if rid not in found:
                    found[rid] = recording.copy()
                    found[rid]["releases"] = list(recording.get("releases", []))
                else:
                    existing = found[rid]["releases"]
                    seen = {x.get("id") for x in existing}
                    existing.extend(x for x in recording.get("releases", [])
                                    if x.get("id") not in seen)
        else:
            record["error"] = result.get("error")
            if "retry_after_seconds" in result:
                record["retry_after_seconds"] = result["retry_after_seconds"]
        row["searches"].append(record)
    ok = sum(x["status"] == "OK" for x in row["searches"])
    row["search_status"] = "OK" if ok == len(queries) else "PARTIAL" if ok else "ERROR"
    releases = {}
    for rid, recording in found.items():
        exact = (normalize(recording.get("title", "")) == normalize(title)
                 and artist_matches(recording, names))
        item = {"recording_mbid": rid, "title": recording.get("title"),
                "artist_credit": recording.get("artist-credit", []),
                "length_ms": recording.get("length"),
                "disambiguation": recording.get("disambiguation"),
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
    row["matched_release_count"] = len(releases)
    team = candidate["team"]
    # Inspect at most four release entities; keep uninspected candidates visible.
    shortlist = sorted(releases.values(), key=lambda x: release_priority(x, team, years))[:4]
    enriched = []
    for release in shortlist:
        release_id = release["id"]
        url = MB + "release/" + release_id + "?inc=labels+release-groups&fmt=json"
        answer = client.get(url)
        check = {"release_mbid": release_id, "source": url, "status": answer["status"]}
        merged = release.copy()
        if answer["status"] == "OK":
            data = answer["data"]
            group = data.get("release-group") or {}
            label_info = data.get("label-info") or []
            check.update(date=data.get("date"), country=data.get("country"),
                         release_group_mbid=group.get("id"),
                         first_release_date=group.get("first-release-date"),
                         primary_type=group.get("primary-type"),
                         secondary_types=group.get("secondary-types") or [],
                         labels=[{"id": (x.get("label") or {}).get("id"),
                                  "name": (x.get("label") or {}).get("name") or "",
                                  "catalog_number": x.get("catalog-number")} for x in label_info])
            merged.update({key: check[key] for key in ("date", "country", "labels", "secondary_types")})
        else:
            check["error"] = answer.get("error")
            if "retry_after_seconds" in answer:
                check["retry_after_seconds"] = answer["retry_after_seconds"]
        check["in_period"] = in_period(merged.get("date"), years)
        row["release_checks"].append(check)
        enriched.append(merged)
    for release in sorted(enriched, key=lambda x: release_priority(x, team, years, labels))[:MAX_RELEASES]:
        release_id = release["id"]
        url = CAA + release_id
        answer = client.get(url)
        check = {"release_mbid": release_id, "source": url,
                 "status": answer["status"], "rights_status": "UNKNOWN",
                 "in_period": in_period(release.get("date"), years),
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
        "successful_searches": sum(r["search_status"] in ("OK", "PARTIAL") for r in rows),
        "complete_searches": sum(r["search_status"] == "OK" for r in rows),
        "partial_searches": sum(r["search_status"] == "PARTIAL" for r in rows),
        "entries_with_period_front_art": sum(any(x["in_period"] and x["front_references"] for x in r["artwork_checks"]) for r in rows),
        "entries_with_release_errors": sum(any(x["status"] == "ERROR" for x in r["release_checks"]) for r in rows),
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
    parser.add_argument("--cache", help="Optional reusable JSON response cache; use a new path for a fresh query")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    client = Client(args.cache)
    rows = []
    for candidate in data["candidates"]:
        row = probe(candidate, client, data["policies"][candidate["team"]])
        rows.append(row)
        print(candidate["track_id"], row["search_status"],
              "leads:", sum(x["name_title_match"] for x in row["recordings"]),
              "front:", any(x["front_references"] for x in row["artwork_checks"]), flush=True)
    summary = summarize(rows)
    summary.update(initial_cache_entries=client.initial_cache_entries,
                   cache_hits=client.cache_hits,
                   network_attempts=client.network_attempts,
                   cooldown_waits=client.cooldown_waits,
                   deferred_calls=client.deferred_calls,
                   final_cache_entries=len(client.cache))
    report = {"schema_version": "0.2", "experiment": data["experiment"],
              "queried_at": datetime.now(timezone.utc).isoformat(),
              "method": "Up to 10 hits per general and period search, four release lookups and three artwork checks per entry; not exhaustive.",
              "sources": ["https://musicbrainz.org/doc/MusicBrainz_API",
                          "https://musicbrainz.org/doc/About/Data_License",
                          "https://musicbrainz.org/doc/Cover_Art_Archive/API"],
              "summary": summary, "entries": rows}
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if summary["complete_searches"] != len(rows) or summary["entries_with_release_errors"] or summary["entries_with_artwork_errors"]:
        print("::warning::Partial catalog coverage; inspect report for failed calls")
    return 0 if summary["successful_searches"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
