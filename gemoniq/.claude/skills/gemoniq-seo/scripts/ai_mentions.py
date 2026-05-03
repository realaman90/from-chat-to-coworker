#!/usr/bin/env python3
"""Brand mentions in AI search answers via DataForSEO AI Mode SERP.

Runs a set of queries through Google AI Mode (which mirrors how Google AI
Overviews and Gemini respond) and checks whether a target brand is mentioned
in the answer or cited as a source. This is the cheapest proxy available
for AI visibility across platforms.

Usage:
    python ai_mentions.py --brand "Gemoniq" --queries "best ai marketing agency" "ai seo tools"
    python ai_mentions.py --brand "Acme" --queries-file queries.txt --output mentions.json
"""
from __future__ import annotations

import argparse
import json
import sys

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--brand", required=True, help="Brand name to search for in AI answers")
    p.add_argument("--queries", nargs="*", default=[], help="One or more queries to test")
    p.add_argument("--queries-file", help="Path to newline-separated queries file")
    p.add_argument("--location")
    p.add_argument("--language")
    p.add_argument("--competitors", nargs="*", default=[], help="Also track these competitor names")
    p.add_argument("--output", help="JSON output file")
    p.add_argument("--login")
    p.add_argument("--password")
    return p.parse_args()


def load_queries(args) -> list[str]:
    q = list(args.queries or [])
    if args.queries_file:
        with open(args.queries_file) as fh:
            q.extend(line.strip() for line in fh if line.strip() and not line.startswith("#"))
    if not q:
        die("provide at least one query via --queries or --queries-file")
    return q


def run_query(client: DataForSEO, query: str, location: str, language: str) -> dict:
    """Call Google AI Mode (if available) falling back to SERP with AI Overview detection."""
    payload = [{
        "keyword": query,
        "location_name": location,
        "language_code": language,
        "device": "desktop",
        "depth": 20,
    }]
    data = client.post("/v3/serp/google/ai_mode/live/advanced", payload)
    results = DataForSEO.first_task_result(data)
    if results:
        return _parse_ai_mode_result(results[0])

    # Fallback: regular SERP with AI Overview block
    data2 = client.post("/v3/serp/google/organic/live/advanced", payload)
    results2 = DataForSEO.first_task_result(data2)
    if results2:
        return _parse_serp_fallback(results2[0])
    return {"answer_text": "", "references": [], "source": "none"}


def _parse_ai_mode_result(res: dict) -> dict:
    items = res.get("items") or []
    answer = ""
    refs: list[dict] = []
    for it in items:
        if it.get("type") in ("ai_mode_answer", "ai_overview", "generative_ai_answer"):
            answer = (answer + " " + (it.get("text") or it.get("answer") or "")).strip()
            for r in it.get("references") or []:
                refs.append({
                    "title": r.get("title"),
                    "url": r.get("url"),
                    "domain": r.get("domain"),
                })
    return {"answer_text": answer, "references": refs, "source": "ai_mode"}


def _parse_serp_fallback(res: dict) -> dict:
    items = res.get("items") or []
    for it in items:
        if it.get("type") in ("ai_overview", "generative_ai_answer"):
            refs = [
                {"title": r.get("title"), "url": r.get("url"), "domain": r.get("domain")}
                for r in (it.get("references") or [])
            ]
            return {
                "answer_text": it.get("text") or it.get("answer") or "",
                "references": refs,
                "source": "ai_overview",
            }
    return {"answer_text": "", "references": [], "source": "no_ai"}


def _mentioned(needle: str, hay_text: str, hay_refs: list[dict]) -> bool:
    if not needle:
        return False
    n = needle.lower().strip()
    if n in (hay_text or "").lower():
        return True
    for r in hay_refs:
        for k in ("title", "url", "domain"):
            v = r.get(k) or ""
            if n in v.lower():
                return True
    return False


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    queries = load_queries(args)

    try:
        client = get_client(args.login, args.password)
    except DataForSEOError as e:
        die(str(e))

    report: list[dict] = []
    summary = {"queries": 0, "brand_cited": 0, "competitors_cited": {c: 0 for c in args.competitors}}

    for q in queries:
        try:
            r = run_query(client, q, location, language)
        except DataForSEOError as e:
            sys.stderr.write(f"warn: query '{q}' failed: {e}\n")
            continue
        brand_cited = _mentioned(args.brand, r["answer_text"], r["references"])
        comp_hits = {c: _mentioned(c, r["answer_text"], r["references"]) for c in args.competitors}
        report.append({
            "query": q,
            "source": r["source"],
            "brand_cited": brand_cited,
            "competitors_cited": comp_hits,
            "answer_excerpt": (r["answer_text"] or "")[:300],
            "references": r["references"],
        })
        summary["queries"] += 1
        if brand_cited:
            summary["brand_cited"] += 1
        for c, hit in comp_hits.items():
            if hit:
                summary["competitors_cited"][c] += 1

    output = {"brand": args.brand, "location": location, "summary": summary, "results": report}

    if args.output:
        with open(args.output, "w") as fh:
            json.dump(output, fh, indent=2)
        print(f"wrote AI mentions report to {args.output}")

    # Always print a summary line
    q_total = summary["queries"]
    if q_total:
        pct = 100 * summary["brand_cited"] / q_total
        print(f"\n{args.brand}: cited in {summary['brand_cited']}/{q_total} AI answers ({pct:.0f}%)")
        for c, n in summary["competitors_cited"].items():
            cpct = 100 * n / q_total
            print(f"  {c}: cited in {n}/{q_total} ({cpct:.0f}%)")
    else:
        print("No queries produced results.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
