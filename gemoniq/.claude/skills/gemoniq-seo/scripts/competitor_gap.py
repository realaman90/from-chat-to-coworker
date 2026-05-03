#!/usr/bin/env python3
"""Competitor keyword gap analysis via DataForSEO Labs domain_intersection.

Returns keywords that a competitor ranks for and a target domain does not.
Use this to build a content roadmap of catch-up opportunities.

Usage:
    python competitor_gap.py --domain mysite.com --competitor rival.com --limit 200
    python competitor_gap.py --domain mysite.com --competitor rival.com \\
        --location "Sweden" --language sv --max-position 20 --output gap.csv
"""
from __future__ import annotations

import argparse
import csv
import sys

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--domain", required=True, help="Your (or client's) domain")
    p.add_argument("--competitor", required=True, help="Competitor domain (the one that IS ranking)")
    p.add_argument("--limit", type=int, default=200, help="Max results (default 200)")
    p.add_argument("--max-position", type=int, default=30, help="Only include where competitor rank <= this (default 30)")
    p.add_argument("--min-volume", type=int, default=0, help="Filter out low-volume keywords")
    p.add_argument("--location", help="Location name")
    p.add_argument("--language", help="Language code")
    p.add_argument("--output", help="CSV file path. Default: pretty table to stdout")
    p.add_argument("--login", help="DataForSEO login (else env/.secrets.json)")
    p.add_argument("--password", help="DataForSEO password (else env/.secrets.json)")
    return p.parse_args()


def fetch_gap(client: DataForSEO, domain: str, competitor: str, limit: int, max_pos: int, location: str, language: str) -> list[dict]:
    # Labs domain_intersection with intersection_mode: "not_intersect"
    # returns keywords competitor has but target does not.
    payload = [{
        "target1": competitor,
        "target2": domain,
        "location_name": location,
        "language_code": language,
        "limit": min(limit, 1000),
        "intersections": False,  # false => non-intersecting (gap)
        "filters": [
            ["first_domain_serp_element.rank_group", "<=", max_pos],
        ],
        "order_by": ["first_domain_serp_element.keyword_data.keyword_info.search_volume,desc"],
    }]
    data = client.post("/v3/dataforseo_labs/google/domain_intersection/live", payload)
    results = DataForSEO.first_task_result(data)
    items = []
    for res in results:
        for item in res.get("items") or []:
            first = item.get("first_domain_serp_element") or {}
            kd = first.get("keyword_data") or {}
            ki = kd.get("keyword_info") or {}
            kp = kd.get("keyword_properties") or {}
            items.append({
                "keyword": kd.get("keyword") or item.get("keyword"),
                "search_volume": ki.get("search_volume") or 0,
                "competitor_position": first.get("rank_group") or first.get("rank_absolute") or "",
                "competitor_url": first.get("url") or "",
                "keyword_difficulty": kp.get("keyword_difficulty") or "",
                "cpc": ki.get("cpc") or 0,
            })
    return items


def write_csv(rows: list[dict], path: str) -> None:
    fieldnames = ["keyword", "search_volume", "competitor_position", "competitor_url", "keyword_difficulty", "cpc"]
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def print_table(rows: list[dict]) -> None:
    if not rows:
        print("(no gap keywords found)")
        return
    print(f"{'keyword':<45} {'vol':>8} {'pos':>4} {'kd':>4}  url")
    print("-" * 110)
    for r in rows[:100]:
        kw = (r['keyword'] or '')[:43]
        url = (r['competitor_url'] or '')[:40]
        print(f"{kw:<45} {r['search_volume']:>8} {str(r['competitor_position']):>4} {str(r['keyword_difficulty']):>4}  {url}")
    if len(rows) > 100:
        print(f"... {len(rows) - 100} more. Use --output to write all to CSV.")


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    try:
        client = get_client(args.login, args.password)
        rows = fetch_gap(client, args.domain, args.competitor, args.limit, args.max_position, location, language)
    except DataForSEOError as e:
        die(str(e))

    rows = [r for r in rows if (r.get("search_volume") or 0) >= args.min_volume]

    if args.output:
        write_csv(rows, args.output)
        print(f"wrote {len(rows)} gap keywords to {args.output}")
    else:
        print_table(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
