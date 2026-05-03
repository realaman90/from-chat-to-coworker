#!/usr/bin/env python3
"""Related keyword expansion via DataForSEO Labs related_keywords.

Expands a seed term using Google's "related keywords" graph with optional
multi-hop depth (related-of-related).

Usage:
    python related_keywords.py --seed "ai seo" --depth 1 --limit 100
    python related_keywords.py --seed "content marketing" --depth 2 --output related.csv
"""
from __future__ import annotations

import argparse
import csv
import sys

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--seed", required=True)
    p.add_argument("--depth", type=int, default=1, help="0=direct only, 1=one hop, 2=two hops (default 1)")
    p.add_argument("--limit", type=int, default=100, help="Per-level limit")
    p.add_argument("--min-volume", type=int, default=0)
    p.add_argument("--location")
    p.add_argument("--language")
    p.add_argument("--output", help="CSV path")
    p.add_argument("--login")
    p.add_argument("--password")
    return p.parse_args()


def fetch(client: DataForSEO, seed: str, limit: int, location: str, language: str, depth: int) -> list[dict]:
    payload = [{
        "keyword": seed,
        "location_name": location,
        "language_code": language,
        "limit": min(limit, 1000),
        "depth": max(0, min(depth, 4)),
        "include_seed_keyword": True,
    }]
    data = client.post("/v3/dataforseo_labs/google/related_keywords/live", payload)
    results = DataForSEO.first_task_result(data)
    items: list[dict] = []
    for res in results:
        for it in res.get("items") or []:
            kd = it.get("keyword_data") or {}
            ki = kd.get("keyword_info") or {}
            items.append({
                "keyword": kd.get("keyword"),
                "search_volume": ki.get("search_volume") or 0,
                "cpc": ki.get("cpc") or 0,
                "competition": ki.get("competition_level") or "",
                "depth": it.get("depth") or 0,
            })
    return items


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    try:
        client = get_client(args.login, args.password)
        rows = fetch(client, args.seed, args.limit, location, language, args.depth)
    except DataForSEOError as e:
        die(str(e))

    rows = [r for r in rows if (r.get("search_volume") or 0) >= args.min_volume]
    rows.sort(key=lambda r: r.get("search_volume") or 0, reverse=True)

    if args.output:
        with open(args.output, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["keyword", "search_volume", "cpc", "competition", "depth"])
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {len(rows)} related keywords to {args.output}")
    else:
        if not rows:
            print("(no results)")
            return 0
        print(f"{'keyword':<50} {'vol':>8} {'cpc':>6} {'depth':>5}")
        print("-" * 75)
        for r in rows[:100]:
            print(f"{(r['keyword'] or '')[:48]:<50} {r['search_volume']:>8} {r['cpc']:>6.2f} {r['depth']:>5}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
