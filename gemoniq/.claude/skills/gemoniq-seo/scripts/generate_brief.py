#!/usr/bin/env python3
"""Generate a content brief for a target keyword using DataForSEO SERP data.

Combines a live SERP pull, People Also Ask questions, related searches, and
related keywords into a single markdown brief you can hand to a writer. The
brief is opinionated for AEO: it surfaces the AI Overview (if any), the
question patterns Google considers relevant, and a required H2/H3 outline.

Usage:
    python generate_brief.py --keyword "ai seo agency" --output brief.md
    python generate_brief.py --keyword "what is aeo" --location "Sweden"
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone

from _dataforseo import DataForSEO, DataForSEOError, default_language, default_location, die, get_client


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--keyword", required=True)
    p.add_argument("--location")
    p.add_argument("--language")
    p.add_argument("--device", choices=["desktop", "mobile"], default="desktop")
    p.add_argument("--output", help="Markdown output file (default: stdout)")
    p.add_argument("--login")
    p.add_argument("--password")
    return p.parse_args()


def fetch_serp(client: DataForSEO, keyword: str, location: str, language: str, device: str) -> dict:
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
        return {}
    return results[0]


def fetch_related(client: DataForSEO, keyword: str, location: str, language: str) -> list[dict]:
    payload = [{
        "keyword": keyword,
        "location_name": location,
        "language_code": language,
        "limit": 30,
        "depth": 1,
        "include_seed_keyword": False,
    }]
    try:
        data = client.post("/v3/dataforseo_labs/google/related_keywords/live", payload)
    except DataForSEOError:
        return []
    results = DataForSEO.first_task_result(data) or []
    out: list[dict] = []
    for res in results:
        for it in res.get("items") or []:
            kd = it.get("keyword_data") or {}
            ki = kd.get("keyword_info") or {}
            out.append({
                "keyword": kd.get("keyword"),
                "search_volume": ki.get("search_volume") or 0,
            })
    out.sort(key=lambda r: r["search_volume"], reverse=True)
    return out[:20]


def parse_serp(res: dict) -> dict:
    items = res.get("items") or []
    organic: list[dict] = []
    paa: list[str] = []
    related: list[str] = []
    ai_overview: dict | None = None
    for it in items:
        typ = it.get("type")
        if typ == "organic":
            organic.append({
                "position": it.get("rank_group"),
                "title": it.get("title") or "",
                "url": it.get("url") or "",
                "domain": it.get("domain") or "",
            })
        elif typ == "people_also_ask":
            for q in it.get("items") or []:
                if q.get("title"):
                    paa.append(q["title"])
        elif typ == "related_searches":
            related.extend(it.get("items") or [])
        elif typ in ("ai_overview", "generative_ai_answer"):
            ai_overview = {
                "text": it.get("text") or it.get("answer") or "",
                "references": [
                    {"title": r.get("title"), "url": r.get("url"), "domain": r.get("domain")}
                    for r in (it.get("references") or [])
                ],
            }
    return {
        "organic": organic[:10],
        "paa": paa[:10],
        "related_searches": related[:10],
        "ai_overview": ai_overview,
    }


def render_brief(keyword: str, location: str, language: str, serp: dict, related_kw: list[dict]) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines: list[str] = []
    lines.append(f"# Content Brief: {keyword}")
    lines.append("")
    lines.append(f"- Generated: {now}")
    lines.append(f"- Location: {location}")
    lines.append(f"- Language: {language}")
    lines.append("")
    lines.append("## Target query")
    lines.append("")
    lines.append(f"`{keyword}`")
    lines.append("")

    ai = serp.get("ai_overview")
    lines.append("## AI Overview status")
    lines.append("")
    if ai:
        lines.append("Google returns an AI Overview for this query.")
        lines.append("")
        excerpt = (ai.get("text") or "")[:600]
        if excerpt:
            lines.append("Current AI Overview excerpt:")
            lines.append("")
            lines.append("> " + excerpt.replace("\n", " "))
            lines.append("")
        refs = ai.get("references") or []
        if refs:
            lines.append(f"AI Overview cites {len(refs)} sources:")
            lines.append("")
            for i, r in enumerate(refs, 1):
                lines.append(f"{i}. {r.get('domain') or ''} - {r.get('title') or ''}")
                if r.get("url"):
                    lines.append(f"   {r['url']}")
            lines.append("")
    else:
        lines.append("No AI Overview present. This query is still dominated by classic organic results.")
        lines.append("")

    lines.append("## Top 10 organic competitors")
    lines.append("")
    lines.append("| # | Domain | Title |")
    lines.append("|---|--------|-------|")
    for o in serp.get("organic") or []:
        title = (o["title"] or "").replace("|", "/")[:70]
        lines.append(f"| {o['position']} | {o['domain']} | {title} |")
    lines.append("")

    paa = serp.get("paa") or []
    lines.append("## Questions to answer (People Also Ask)")
    lines.append("")
    if paa:
        for q in paa:
            lines.append(f"- {q}")
    else:
        lines.append("- (none surfaced by Google)")
    lines.append("")

    lines.append("## Semantic coverage (related keywords)")
    lines.append("")
    if related_kw:
        for r in related_kw:
            lines.append(f"- {r['keyword']} (volume: {r['search_volume']})")
    else:
        lines.append("- (no related keyword data)")
    lines.append("")

    related = serp.get("related_searches") or []
    if related:
        lines.append("## Related searches")
        lines.append("")
        for r in related:
            lines.append(f"- {r}")
        lines.append("")

    lines.append("## Required outline")
    lines.append("")
    lines.append(f"- H1: {keyword.title()}")
    lines.append("- Lead paragraph: one-sentence definition plus one supporting stat")
    lines.append("- H2: Why it matters (include a 2026 stat with source link)")
    lines.append("- H2: How it works (step-by-step or numbered list)")
    if paa:
        lines.append("- H2 set: one H2 per People Also Ask question above, answered in 40-60 words")
    lines.append("- H2: Common mistakes / pitfalls")
    lines.append("- H2: Tools and frameworks (comparison table)")
    lines.append("- H2: FAQ (wrap in FAQPage JSON-LD)")
    lines.append("- Closing CTA")
    lines.append("")

    lines.append("## AEO requirements")
    lines.append("")
    lines.append("- Direct definition in the first 60 words")
    lines.append("- Minimum 3 cited statistics with outbound links to primary sources")
    lines.append("- At least one comparison table (for X vs Y style sub-queries)")
    lines.append("- FAQPage + Article JSON-LD")
    lines.append("- Visible author byline and `Last updated` date")
    lines.append("- Word count: 1200-2000 for guide pages")
    lines.append("")
    lines.append("## Success metrics")
    lines.append("")
    lines.append("- Rank top 10 organic within 90 days")
    lines.append("- Cited in Google AI Overview for target query")
    lines.append("- Cited by at least one of ChatGPT / Perplexity / Claude on brand queries")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    location = default_location(args.location)
    language = default_language(args.language)
    try:
        client = get_client(args.login, args.password)
        raw = fetch_serp(client, args.keyword, location, language, args.device)
        related = fetch_related(client, args.keyword, location, language)
    except DataForSEOError as e:
        die(str(e))

    serp = parse_serp(raw) if raw else {"organic": [], "paa": [], "related_searches": [], "ai_overview": None}
    md = render_brief(args.keyword, location, language, serp, related)

    if args.output:
        with open(args.output, "w") as fh:
            fh.write(md)
        print(f"wrote brief to {args.output}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
