#!/usr/bin/env python3
"""Inspect the Google AI Overview block for a single query.

Returns the AI Overview text (if present), the list of cited sources,
and a note if no AI Overview was triggered. Use this to benchmark what
structure and sources Google currently prefers for a given query.

Usage:
    python ai_overview_check.py --keyword "best ai marketing tools"
    python ai_overview_check.py --keyword "what is aeo" --output overview.json
"""
from __future__ import annotations

import argparse
import json
import sys

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--keyword", required=True)
    p.add_argument("--location")
    p.add_argument("--language")
    p.add_argument("--device", choices=["desktop", "mobile"], default="desktop")
    p.add_argument("--output")
    p.add_argument("--login")
    p.add_argument("--password")
    return p.parse_args()


def fetch(client: DataForSEO, keyword: str, location: str, language: str, device: str) -> dict:
    payload = [{
        "keyword": keyword,
        "location_name": location,
        "language_code": language,
        "device": device,
        "depth": 20,
    }]
    data = client.post("/v3/serp/google/organic/live/advanced", payload)
    results = DataForSEO.first_task_result(data)
    if not results:
        return {"keyword": keyword, "has_ai_overview": False, "text": "", "references": []}
    items = results[0].get("items") or []
    for it in items:
        if it.get("type") in ("ai_overview", "generative_ai_answer"):
            refs = [
                {
                    "position": i + 1,
                    "title": r.get("title"),
                    "url": r.get("url"),
                    "domain": r.get("domain"),
                }
                for i, r in enumerate(it.get("references") or [])
            ]
            return {
                "keyword": keyword,
                "has_ai_overview": True,
                "text": it.get("text") or it.get("answer") or "",
                "references": refs,
                "reference_count": len(refs),
            }
    return {"keyword": keyword, "has_ai_overview": False, "text": "", "references": []}


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    try:
        client = get_client(args.login, args.password)
        r = fetch(client, args.keyword, location, language, args.device)
    except DataForSEOError as e:
        die(str(e))

    if args.output:
        with open(args.output, "w") as fh:
            json.dump(r, fh, indent=2)
        print(f"wrote to {args.output}")

    print(f"\nQuery: {r['keyword']}")
    if not r["has_ai_overview"]:
        print("No AI Overview present for this query.")
        print("This usually means Google didn't think the query warranted a generative answer.")
        return 0

    print(f"AI Overview present. {len(r['references'])} sources cited.\n")
    print("Answer (first 600 chars):")
    print("  " + (r["text"][:600] or "(empty)"))
    print("\nCited sources:")
    for ref in r["references"]:
        print(f"  {ref['position']:>2}. {ref['domain'] or '':<30} -- {(ref['title'] or '')[:60]}")
        if ref.get("url"):
            print(f"      {ref['url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
