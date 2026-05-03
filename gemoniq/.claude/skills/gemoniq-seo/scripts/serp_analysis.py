#!/usr/bin/env python3
"""Live Google SERP inspection via DataForSEO SERP google/organic/live/advanced.

Returns top 10 organic results, SERP features present, AI Overview if any,
People Also Ask questions, and related searches.

Usage:
    python serp_analysis.py --keyword "best ai marketing tools 2026"
    python serp_analysis.py --keyword "crm for agencies" --location "Sweden" --language sv
    python serp_analysis.py --keyword "seo audit" --device mobile --output serp.json
"""
from __future__ import annotations

import argparse
import json
import sys

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--keyword", required=True, help="Search query")
    p.add_argument("--location", help="Location name")
    p.add_argument("--language", help="Language code")
    p.add_argument("--device", choices=["desktop", "mobile"], default="desktop")
    p.add_argument("--depth", type=int, default=20, help="Number of results to fetch (default 20)")
    p.add_argument("--output", help="Output JSON file (default: pretty to stdout)")
    p.add_argument("--login")
    p.add_argument("--password")
    return p.parse_args()


def fetch_serp(client: DataForSEO, keyword: str, location: str, language: str, device: str, depth: int) -> dict:
    payload = [{
        "keyword": keyword,
        "location_name": location,
        "language_code": language,
        "device": device,
        "depth": depth,
    }]
    data = client.post("/v3/serp/google/organic/live/advanced", payload)
    results = DataForSEO.first_task_result(data)
    if not results:
        return {"keyword": keyword, "organic_results": [], "serp_features": [], "ai_overview": None, "people_also_ask": [], "related_searches": []}
    res = results[0]
    items = res.get("items") or []

    organic = []
    paa = []
    related = []
    ai_overview = None
    features = set()

    for it in items:
        typ = it.get("type")
        features.add(typ)
        if typ == "organic":
            organic.append({
                "position": it.get("rank_group"),
                "title": it.get("title"),
                "url": it.get("url"),
                "description": it.get("description"),
                "domain": it.get("domain"),
            })
        elif typ == "people_also_ask":
            for q in it.get("items") or []:
                paa.append({
                    "question": q.get("title"),
                    "answer_url": (q.get("expanded_element") or [{}])[0].get("url") if q.get("expanded_element") else None,
                })
        elif typ == "related_searches":
            related.extend(it.get("items") or [])
        elif typ in ("ai_overview", "generative_ai_answer"):
            ai_overview = {
                "text": it.get("text") or it.get("answer"),
                "references": [
                    {"title": r.get("title"), "url": r.get("url"), "domain": r.get("domain")}
                    for r in (it.get("references") or [])
                ],
            }

    return {
        "keyword": keyword,
        "location": location,
        "language": language,
        "device": device,
        "organic_results": organic[:10],
        "serp_features": sorted(f for f in features if f),
        "ai_overview": ai_overview,
        "people_also_ask": paa,
        "related_searches": related,
        "total_organic": len(organic),
    }


def print_report(r: dict) -> None:
    print(f"\nSERP for: {r['keyword']}  ({r['location']} / {r['language']} / {r['device']})")
    print("=" * 80)
    print(f"SERP features: {', '.join(r['serp_features']) or 'none'}")
    if r.get("ai_overview"):
        print("\nAI OVERVIEW PRESENT")
        refs = r["ai_overview"].get("references") or []
        if refs:
            print(f"  Cited sources ({len(refs)}):")
            for i, ref in enumerate(refs[:10], 1):
                print(f"    {i}. {ref.get('domain') or ref.get('url')} -- {ref.get('title', '')[:60]}")
    print("\nTop 10 organic:")
    for o in r.get("organic_results") or []:
        print(f"  {o['position']:>2}. {o['domain'] or '':<30} {(o['title'] or '')[:60]}")
    if r.get("people_also_ask"):
        print(f"\nPeople Also Ask ({len(r['people_also_ask'])}):")
        for q in r["people_also_ask"][:8]:
            print(f"  - {q['question']}")
    if r.get("related_searches"):
        print(f"\nRelated searches: {', '.join(r['related_searches'][:10])}")


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    try:
        client = get_client(args.login, args.password)
        report = fetch_serp(client, args.keyword, location, language, args.device, args.depth)
    except DataForSEOError as e:
        die(str(e))

    if args.output:
        with open(args.output, "w") as fh:
            json.dump(report, fh, indent=2)
        print(f"wrote SERP report to {args.output}")
    else:
        print_report(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
