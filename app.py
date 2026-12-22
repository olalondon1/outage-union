"""Merge outage windows independently for each site."""
import argparse
import csv
from collections import defaultdict
from datetime import datetime, timezone


def instant(value):
    stamp = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    if stamp.utcoffset() is None:
        raise ValueError("include a UTC offset or Z")
    return stamp.astimezone(timezone.utc)


def report(stream):
    rows = csv.DictReader(stream)
    if not {"site", "start", "end"}.issubset(rows.fieldnames or []):
        raise ValueError("expected site,start,end")
    sites = defaultdict(list)
    for row in rows:
        try:
            site = (row["site"] or "").strip()
            start, end = (instant(row[k] or "") for k in ("start", "end"))
            if not site or end <= start:
                raise ValueError("require a site and a positive duration")
            sites[site].append((start, end))
        except ValueError as exc:
            raise ValueError(f"line {rows.line_num}: {exc}") from exc
    for site, windows in sorted(sites.items()):
        merged = []
        for start, end in sorted(windows):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(end, merged[-1][1])
            else:
                merged.append([start, end])
        durations = [(b - a).total_seconds() / 60 for a, b in merged]
        yield site, len(windows), len(merged), sum(durations), max(durations)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
            data = list(report(source))
        print("Site | Reports | Outages | Total min | Longest min")
        for row in data:
            print("{} | {} | {} | {:.2f} | {:.2f}".format(*row))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
