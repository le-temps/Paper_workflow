"""Compare local bibliographic records. Only --online sends public DOI identifiers."""
import argparse
import csv
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import sys
import time
import unicodedata
from urllib import error, parse, request

FIELDS = ("doi", "title", "authors", "year", "journal", "volume", "issue", "pages", "article")
HOSTS = {"crossref": "https://api.crossref.org/works/",
         "datacite": "https://api.datacite.org/dois/",
         "openalex": "https://api.openalex.org/works/https://doi.org/"}


def clean(value):
    return html.unescape(re.sub(r"<[^<>]*>", " ", str(value or ""))).strip()


def identifier(text):
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", str(text or "").strip(), flags=re.I)
    return value.casefold()


def valid(doi):
    # A deliberately conservative transport subset. Other forms need manual lookup.
    return (len(doi) <= 250 and ".." not in doi and "://" not in doi
            and bool(re.fullmatch(r"10\.[0-9]{4,9}/[-a-z0-9_.()/:;+]+", doi)))


def norm(value, field=""):
    value = unicodedata.normalize("NFKC", clean(value)).casefold()
    if field == "doi":
        return identifier(value)
    if field == "pages":
        return re.sub(r"\s+", "", re.sub("[–—−]", "-", value))
    if field in ("title", "journal"):
        return " ".join(value.split()).strip(" .")
    if field == "authors":
        return [re.sub(r"[\s.,]+", "", name) for name in value.split(";")]
    return value


def names(authors):
    return "; ".join(clean(a.get("literal") or a.get("name") or
                            " ".join(str(a.get(k) or "") for k in ("given", "family")))
                     for a in (authors or []))


def year(obj):
    dates = (obj or {}).get("date-parts") or [[]]
    return str(dates[0][0]) if dates[0] else ""


def convert(source, item):
    """Normalize registry fields without silently substituting publication dates."""
    if not isinstance(item, dict):
        raise ValueError("expected a metadata object")
    if source == "datacite":
        d = item["data"]["attributes"]
        journal = d.get("container") or {}
        return dict(doi=d.get("doi"), title=(d.get("titles") or [{}])[0].get("title"),
                    year=d.get("publicationYear"), journal=journal.get("title"),
                    volume=journal.get("volume"), issue=journal.get("issue"),
                    authors=names([{"name": " ".join(filter(None, (a.get("givenName"), a.get("familyName"))))
                                    if a.get("familyName") else a.get("name")}
                                   for a in d.get("creators", [])]),
                    notices=[r.get("relationType") for r in d.get("relatedIdentifiers", [])
                             if r.get("relationType") in {"IsNewVersionOf", "IsPreviousVersionOf",
                                                         "IsObsoletedBy", "Obsoletes"}])
    if source == "openalex":
        vol = item.get("biblio") or {}
        page = "-".join(str(s) for s in (vol.get("first_page"), vol.get("last_page")) if s)
        journal = (item.get("primary_location") or {}).get("source") or {}
        return dict(doi=item.get("doi"), title=item.get("title"), year=item.get("publication_year"),
                    authors="; ".join((a.get("author") or {}).get("display_name") or ""
                                      for a in item.get("authorships", [])),
                    journal=journal.get("display_name"), volume=vol.get("volume"),
                    issue=vol.get("issue"), pages=page,
                    notices=["retraction flag"] if item.get("is_retracted") else [])
    d = item["message"] if source == "crossref" else item
    def first(key):
        value = d.get(key) or ""
        return value[0] if isinstance(value, list) else value
    return dict(id=d.get("citation-key") or d.get("id"), doi=d.get("DOI"), title=first("title"),
                authors=names(d.get("author")), year=year(d.get("issued") or d.get("published")),
                journal=first("container-title"), volume=d.get("volume"), issue=d.get("issue"),
                pages=d.get("page"), article=d.get("article-number"),
                online=year(d.get("published-online")), print=year(d.get("published-print")),
                notices=[key for key in ("update-to", "updated-by", "update-policy-change")
                         if d.get(key)])


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        if path.suffix.lower() == ".json":
            rows = json.load(f)
            if not isinstance(rows, list):
                raise ValueError("CSL-JSON must contain an array")
            rows = [convert("csl", x) for x in rows]
        else:
            reader = csv.DictReader(f, strict=True)
            if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
                raise ValueError("missing or duplicate CSV headers")
            rows = list(reader)
            if any(None in row or None in row.values() for row in rows):
                raise ValueError("CSV row length does not match the header")
    if not rows:
        raise ValueError("empty bibliography")
    ids = set()
    for i, row in enumerate(rows, 1):
        key = str(row.get("id") or i).strip()
        if not key or key in ids:
            raise ValueError(f"invalid or duplicate id at record {i}")
        ids.add(key)
        row["id"] = key
        row["doi"] = identifier(row.get("doi"))
        if not row["doi"] and not norm(row.get("title")):
            raise ValueError(f"{key} needs doi or title")
    return rows


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(source, doi, timeout):
    if not valid(doi):
        raise ValueError("manual DOI lookup needed")
    url = HOSTS[source] + parse.quote(doi, safe="/")
    req = request.Request(url, headers={"User-Agent": "paper-workflow/1.0 (bibliography check)",
                                        "Accept": "application/json"})
    opener = request.build_opener(NoRedirect)
    with opener.open(req, timeout=timeout) as res:
        body = res.read(4_000_001)
        if len(body) > 4_000_000:
            raise ValueError("metadata too large")
    item = convert(source, json.loads(body))
    if identifier(item.get("doi")) != doi:
        raise ValueError("response does not identify requested DOI")
    return item


def compare(base, other):
    differences, matched, missing = {}, [], []
    for field in FIELDS:
        left, right = base.get(field), other.get(field)
        if not clean(left) or not clean(right):
            if clean(left) or clean(right):
                missing.append(field)
        elif norm(left, field) != norm(right, field):
            differences[field] = [clean(left), clean(right)]
        else:
            matched.append(field)
    notices = other.get("notices", [])
    status = "review" if differences or notices else "partial"
    if status == "partial" and {"doi", "title", "year", "authors"} <= set(matched):
        status = "core-match"
    return dict(status=status, matched=matched, differences=differences, unpaired=missing,
                notices=notices, details={k: clean(other[k]) for k in (*FIELDS, "print", "online")
                                          if other.get(k)})


def audit(rows, libraries, online, timeout):
    history, cached, blocked, last = {}, {}, set(), {}
    for item in rows:
        key, doi, title = item["id"], item["doi"], norm(item.get("title"), "title")
        record = dict(id=key, doi=doi, flags=[], comparisons={})
        for kind, value in [("doi", doi), ("title", title)]:
            if value:
                previous = history.setdefault((kind, value), key)
                if previous != key:
                    record["flags"].append(f"repeated {kind} with {previous}")
        if not valid(doi):
            record["flags"].append("missing or nonstandard DOI, check manually")
        for name, lib in libraries:
            found = [s for s in lib if doi and s["doi"] == doi]
            if not found and title:
                found = [s for s in lib if norm(s.get("title"), "title") == title]
            if len(found) == 1:
                record["comparisons"][name] = compare(item, found[0])
            else:
                record["comparisons"][name] = {"status": "ambiguous" if found else "no-candidate"}
        for source in online if valid(doi) else ():
            cache = (source, doi)
            if cache not in cached:
                if source in blocked:
                    cached[cache] = "paused-after-rate-or-access-limit"
                else:
                    delay = last.get(source, 0) + 1.1 - time.monotonic()
                    if delay > 0:
                        time.sleep(delay)
                    last[source] = time.monotonic()
                    try:
                        cached[cache] = fetch(source, doi, timeout)
                    except error.HTTPError as exc:
                        cached[cache] = f"HTTP {exc.code}"
                        if exc.code in {401, 403, 429}:
                            blocked.add(source)
                    except (ValueError, TypeError, OSError, KeyError, AttributeError, IndexError) as exc:
                        cached[cache] = "unavailable " + type(exc).__name__
            result = cached[cache]
            record["comparisons"][source] = (compare(item, result) if isinstance(result, dict)
                                               else {"status": result})
        record["needs_review"] = bool(record["flags"] or not record["comparisons"]
                                      or any(r["status"] != "core-match" or r["unpaired"]
                                             for r in record["comparisons"].values()))
        yield record


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bibliography", type=Path)
    cli.add_argument("--against", type=Path, action="append", default=[], help="CSV or CSL-JSON")
    cli.add_argument("--online", choices=HOSTS, nargs="+", default=[])
    cli.add_argument("--timeout", type=int, default=12)
    cli.add_argument("--report", type=Path, help="new local JSON file")
    args = cli.parse_args(argv)
    if not (1 <= args.timeout <= 60):
        cli.error("timeout must be between 1 and 60 seconds")
    if args.report and args.report.exists():
        cli.error("report file already exists")
    try:
        rows = load(args.bibliography)
        libs = []
        for index, file in enumerate(args.against, 1):
            if file.samefile(args.bibliography) or file.read_bytes() == args.bibliography.read_bytes():
                raise ValueError("use a different source for comparison")
            libs.append((f"local{index}-{file.name}", load(file)))
        results = list(audit(rows, libs, dict.fromkeys(args.online), args.timeout))
        pending = sum(r["needs_review"] for r in results)
        report = dict(checked_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      scope="Metadata only. Read the source to assess each claim.",
                      total=len(results), needs_review=pending, records=results)
        data = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False)
        if args.report:
            with args.report.open("x", encoding="utf-8") as out:
                out.write(data + "\n")
            print(f"records={len(results)} needs_review={pending}")
        else:
            print(data)
        return int(bool(pending))
    except (OSError, ValueError, KeyError, csv.Error, AttributeError, TypeError, IndexError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
