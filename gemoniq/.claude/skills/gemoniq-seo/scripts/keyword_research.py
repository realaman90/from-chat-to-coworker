#!/usr/bin/env python3
"""Keyword research via DataForSEO Labs keyword_ideas.

Given a seed keyword, returns expanded keyword ideas with search volume,
CPC, competition, and keyword difficulty.

Usage:
    python keyword_research.py --seed "ai marketing agency" --limit 100
    python keyword_research.py --seed "ai seo" --location "Sweden" --language sv
    python keyword_research.py --seed "crm for agencies" --min-volume 100 --output kw.csv
"""
from __future__ import annotations

import argparse
import csv
import sys

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--seed", required=True, help="Seed keyword to expand from")
    p.add_argument("--limit", type=int, default=100, help="Max results (default 100)")
    p.add_argument("--location", help="Location name, e.g. 'United States' or 'Sweden'")
    p.add_argument("--language", help="Language code, e.g. 'en' or 'sv'")
    p.add_argument("--min-volume", type=int, default=0, help="Filter out keywords with lower volume")
    p.add_argument("--output", help="CSV file path. Default: pretty table to stdout")
    p.add_argument("--login", help="DataForSEO login (else env/.secrets.json)")
    p.add_argument("--password", help="DataForSEO password (else env/.secrets.json)")
    return p.parse_args()


def fetch_ideas(client: DataForSEO, seed: str, limit: int, location: str, language: str) -> list[dict]:
    payload = [{
        "keywords": [seed],
        "location_name": location,
        "language_code": language,
        "limit": min(limit, 1000),
        "include_seed_keyword": True,
        "order_by": ["keyword_info.search_volume,desc"],
    }]
    data = client.post("/v3/dataforseo_labs/google/keyword_ideas/live", payload)
    results = DataForSEO.first_task_result(data)
    items = []
    for res in results:
        for item in res.get("items") or []:
            ki = item.get("keyword_info") or {}
            kp = item.get("keyword_properties") or {}
            si = item.get("search_intent_info") or {}
            items.append({
                "keyword": item.get("keyword"),
                "search_volume": ki.get("search_volume") or 0,
                "cpc": ki.get("cpc") or 0,
                "competition": ki.get("competition_level") or "",
                "keyword_difficulty": kp.get("keyword_difficulty") or "",
                "search_intent": (si.get("main_intent") or "").lower(),
            })
    return items


def write_csv(rows: list[dict], path: str) -> None:
    if not rows:
        sys.stderr.write("no results to write\n")
        return
    fieldnames = ["keyword", "search_volume", "cpc", "competition", "keyword_difficulty", "search_intent"]
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def print_table(rows: list[dict]) -> None:
    if not rows:
        print("(no results)")
        return
    print(f"{'keyword':<50} {'vol':>8} {'cpc':>6} {'comp':<10} {'kd':>4} intent")
    print("-" * 95)
    for r in rows:
        kw = (r['keyword'] or '')[:48]
        print(f"{kw:<50} {r['search_volume']:>8} {r['cpc']:>6.2f} {str(r['competition']):<10} {str(r['keyword_difficulty']):>4} {r['search_intent']}")


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    try:
        client = get_client(args.login, args.password)
        rows = fetch_ideas(client, args.seed, args.limit, location, language)
    except DataForSEOError as e:
        die(str(e))

    rows = [r for r in rows if (r.get("search_volume") or 0) >= args.min_volume]
    rows.sort(key=lambda r: r.get("search_volume") or 0, reverse=True)

    if args.output:
        write_csv(rows, args.output)
        print(f"wrote {len(rows)} rows to {args.output}")
    else:
        print_table(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
