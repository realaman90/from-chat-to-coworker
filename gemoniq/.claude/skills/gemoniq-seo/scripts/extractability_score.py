#!/usr/bin/env python3
"""Score a web page for AI citation extractability.

Fetches a URL and runs a 10-point checklist that AI systems look for when
deciding whether a page is worth citing in a generative answer. Returns a
0-100 score with pass/fail per check and specific remediation suggestions.

Does NOT require DataForSEO credentials. Works on any public URL.

Usage:
    python extractability_score.py --url https://example.com/blog/post
    python extractability_score.py --url https://example.com/post --output score.json
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from typing import Any


def _ensure(pkg: str, import_name: str | None = None) -> None:
    name = import_name or pkg
    try:
        __import__(name)
        return
    except ImportError:
        pass
    sys.stderr.write(f"[extractability] installing missing dep: {pkg}\n")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "-q", pkg],
        stdout=sys.stderr,
        stderr=sys.stderr,
    )


_ensure("requests")
_ensure("beautifulsoup4", "bs4")
_ensure("lxml")

import requests  # noqa: E402
from bs4 import BeautifulSoup  # noqa: E402


USER_AGENT = (
    "Mozilla/5.0 (compatible; GemoniqExtractabilityBot/1.0; "
    "+https://gemoniq.com/skills)"
)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--url", required=True)
    p.add_argument("--output", help="JSON output file")
    p.add_argument("--timeout", type=int, default=20)
    return p.parse_args()


def fetch(url: str, timeout: int) -> tuple[str, int]:
    r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout, allow_redirects=True)
    return r.text, r.status_code


def check_definition_block(soup: BeautifulSoup) -> dict:
    """Is there a clear definition in the first 2-3 paragraphs?"""
    body = soup.find("article") or soup.find("main") or soup.body or soup
    paragraphs = body.find_all("p", limit=5) if body else []
    first_text = " ".join(p.get_text(" ", strip=True) for p in paragraphs[:3]).lower()
    # Heuristics: "is a", "refers to", "means", "defined as", definition-y opening
    definition_patterns = [" is a ", " is an ", " refers to ", " means ", " defined as ", " is the "]
    has_def = any(pat in first_text for pat in definition_patterns)
    return {
        "check": "definition_block",
        "pass": has_def and len(first_text) > 80,
        "detail": "Lead paragraph should contain a direct definition for 'What is X?' queries.",
    }


def check_statistics(soup: BeautifulSoup) -> dict:
    """Does the content have numeric statistics?"""
    text = (soup.body or soup).get_text(" ", strip=True) if soup else ""
    # Simple heuristic: percentages, $ amounts, numbers >= 3 digits
    stats = re.findall(r"\b\d{1,3}(?:[,.]\d{3})*(?:\.\d+)?\s*%|\$\s*\d+|\b\d{3,}\b", text)
    return {
        "check": "statistics_present",
        "pass": len(stats) >= 3,
        "detail": f"Found {len(stats)} numeric data points. Target >= 3 cited stats with sources.",
    }


def check_citations(soup: BeautifulSoup) -> dict:
    """Are there outbound citations/links to sources?"""
    body = soup.find("article") or soup.find("main") or soup.body or soup
    links = body.find_all("a", href=True) if body else []
    external = [l for l in links if l["href"].startswith(("http://", "https://"))]
    return {
        "check": "citations_present",
        "pass": len(external) >= 3,
        "detail": f"Found {len(external)} external links. AI favors content that cites authoritative sources (Princeton GEO study: +40% visibility).",
    }


def check_headings(soup: BeautifulSoup) -> dict:
    """H2/H3 structure matches natural-language queries?"""
    headings = soup.find_all(["h2", "h3"]) if soup else []
    h_texts = [h.get_text(strip=True) for h in headings]
    question_like = sum(1 for h in h_texts if "?" in h or h.lower().startswith(("how ", "what ", "why ", "when ", "where ", "which ", "is ", "are ", "can ", "should ", "do ", "does ")))
    return {
        "check": "query_matching_headings",
        "pass": len(headings) >= 3 and question_like >= 1,
        "detail": f"Found {len(headings)} H2/H3, {question_like} question-style. Use H2/H3 that match how people phrase queries.",
    }


def check_faq(soup: BeautifulSoup) -> dict:
    """Dedicated FAQ block?"""
    text = (soup.body or soup).get_text(" ", strip=True).lower() if soup else ""
    has_faq_header = "frequently asked questions" in text or bool(soup.find(lambda t: t.name in ("h2", "h3") and "faq" in t.get_text(strip=True).lower()))
    # Also check JSON-LD for FAQPage
    has_faq_schema = False
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(s.string or "{}")
            if isinstance(d, dict) and d.get("@type") == "FAQPage":
                has_faq_schema = True
            elif isinstance(d, list) and any(x.get("@type") == "FAQPage" for x in d if isinstance(x, dict)):
                has_faq_schema = True
        except (ValueError, TypeError):
            continue
    return {
        "check": "faq_block",
        "pass": has_faq_header or has_faq_schema,
        "detail": "Add an FAQ section with natural-language questions. Bonus: wrap it in FAQPage JSON-LD.",
    }


def check_schema(soup: BeautifulSoup) -> dict:
    """JSON-LD structured data present?"""
    scripts = soup.find_all("script", type="application/ld+json") if soup else []
    types: list[str] = []
    for s in scripts:
        try:
            d = json.loads(s.string or "{}")
        except (ValueError, TypeError):
            continue
        if isinstance(d, dict):
            t = d.get("@type")
            if t:
                types.append(t if isinstance(t, str) else ",".join(t))
        elif isinstance(d, list):
            for x in d:
                if isinstance(x, dict) and x.get("@type"):
                    types.append(x["@type"] if isinstance(x["@type"], str) else ",".join(x["@type"]))
    return {
        "check": "json_ld_schema",
        "pass": len(types) > 0,
        "detail": f"Schema types found: {', '.join(types) if types else 'none'}. At minimum add Article + (FAQPage or HowTo if applicable).",
    }


def check_author(soup: BeautifulSoup) -> dict:
    """Author attribution visible?"""
    # Look in JSON-LD first
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(s.string or "{}")
            if isinstance(d, dict) and d.get("author"):
                return {"check": "author_attribution", "pass": True, "detail": "Author found in JSON-LD."}
            if isinstance(d, list):
                for x in d:
                    if isinstance(x, dict) and x.get("author"):
                        return {"check": "author_attribution", "pass": True, "detail": "Author found in JSON-LD."}
        except (ValueError, TypeError):
            continue
    # Meta and inline hints
    meta_author = soup.find("meta", attrs={"name": "author"})
    if meta_author and meta_author.get("content"):
        return {"check": "author_attribution", "pass": True, "detail": f"<meta name=author> = {meta_author['content']}"}
    byline = soup.find(class_=re.compile(r"(author|byline)", re.I))
    if byline:
        return {"check": "author_attribution", "pass": True, "detail": "Author byline found in class='author'."}
    return {"check": "author_attribution", "pass": False, "detail": "No author attribution found. Add meta tag, byline, or JSON-LD author."}


def check_freshness(soup: BeautifulSoup) -> dict:
    """Last updated / publish date visible?"""
    # JSON-LD date
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(s.string or "{}")
            for entry in (d if isinstance(d, list) else [d]):
                if isinstance(entry, dict) and (entry.get("dateModified") or entry.get("datePublished")):
                    return {"check": "freshness_signal", "pass": True, "detail": "Date found in JSON-LD."}
        except (ValueError, TypeError):
            continue
    # Meta tags
    for name in ("article:modified_time", "article:published_time", "date", "pubdate"):
        m = soup.find("meta", attrs={"property": name}) or soup.find("meta", attrs={"name": name})
        if m and m.get("content"):
            return {"check": "freshness_signal", "pass": True, "detail": f"<meta {name}> = {m['content']}"}
    # Visible "Last updated" text
    text = (soup.body or soup).get_text(" ", strip=True).lower() if soup else ""
    if "last updated" in text or "updated on" in text or "published" in text:
        return {"check": "freshness_signal", "pass": True, "detail": "Visible 'last updated' text."}
    return {"check": "freshness_signal", "pass": False, "detail": "No freshness signal. Add a visible 'Last updated: [date]' and dateModified in JSON-LD."}


def check_content_length(soup: BeautifulSoup) -> dict:
    body = soup.find("article") or soup.find("main") or soup.body or soup
    words = len((body.get_text(" ", strip=True) if body else "").split())
    return {
        "check": "content_depth",
        "pass": words >= 800,
        "detail": f"Word count: {words}. AI prefers comprehensive content (800+ words for guides, 400+ for FAQs).",
    }


def check_comparison_table(soup: BeautifulSoup) -> dict:
    tables = soup.find_all("table") if soup else []
    # Any table with at least 2 rows and headers
    good = [t for t in tables if len(t.find_all("tr")) >= 3 and t.find("th")]
    return {
        "check": "comparison_table",
        "pass": len(good) >= 1,
        "detail": "Tables beat prose for comparison content (X vs Y queries). Found "
                  f"{len(good)} structured table(s).",
    }


CHECKS = [
    check_definition_block,
    check_statistics,
    check_citations,
    check_headings,
    check_faq,
    check_schema,
    check_author,
    check_freshness,
    check_content_length,
    check_comparison_table,
]


def score_page(html: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    results = [c(soup) for c in CHECKS]
    passed = sum(1 for r in results if r["pass"])
    score = int(round(100 * passed / len(results)))
    return {
        "score": score,
        "passed": passed,
        "total": len(results),
        "checks": results,
    }


def main() -> int:
    args = parse_args()
    try:
        html, status = fetch(args.url, args.timeout)
    except Exception as e:
        sys.stderr.write(f"error: fetch failed: {e}\n")
        return 1
    if status >= 400:
        sys.stderr.write(f"error: HTTP {status} from {args.url}\n")
        return 1

    report = score_page(html)
    report["url"] = args.url
    report["http_status"] = status

    if args.output:
        with open(args.output, "w") as fh:
            json.dump(report, fh, indent=2)
        print(f"wrote report to {args.output}")

    print(f"\nExtractability score for {args.url}")
    print(f"  Score: {report['score']}/100  ({report['passed']}/{report['total']} checks passed)")
    print()
    for c in report["checks"]:
        mark = "PASS" if c["pass"] else "FAIL"
        print(f"  [{mark}] {c['check']}")
        print(f"         {c['detail']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
