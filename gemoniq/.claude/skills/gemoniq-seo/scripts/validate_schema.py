#!/usr/bin/env python3
"""Validate JSON-LD structured data on a page (or a raw JSON file).

Not a full schema.org validator. Checks the fields that Google and AI
systems actually consume: @context, @type, required fields per type, and
common shape mistakes (author as string vs object, missing dateModified,
FAQPage without mainEntity, etc.).

Usage:
    python validate_schema.py --url https://example.com/blog/post
    python validate_schema.py --file schema.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys


def _ensure(pkg: str, import_name: str | None = None) -> None:
    name = import_name or pkg
    try:
        __import__(name)
        return
    except ImportError:
        pass
    sys.stderr.write(f"[validate_schema] installing missing dep: {pkg}\n")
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


REQUIRED_FIELDS: dict[str, list[str]] = {
    "Article": ["headline", "author", "datePublished"],
    "NewsArticle": ["headline", "author", "datePublished"],
    "BlogPosting": ["headline", "author", "datePublished"],
    "FAQPage": ["mainEntity"],
    "HowTo": ["name", "step"],
    "Product": ["name"],
    "Organization": ["name", "url"],
    "WebSite": ["name", "url"],
    "BreadcrumbList": ["itemListElement"],
    "Person": ["name"],
}

RECOMMENDED_FIELDS: dict[str, list[str]] = {
    "Article": ["dateModified", "image", "publisher", "description"],
    "NewsArticle": ["dateModified", "image", "publisher"],
    "BlogPosting": ["dateModified", "image", "publisher"],
    "Product": ["image", "brand", "offers", "description"],
    "Organization": ["logo", "sameAs"],
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--url")
    g.add_argument("--file", help="Path to a raw .json file with JSON-LD")
    p.add_argument("--timeout", type=int, default=20)
    return p.parse_args()


def extract_blocks_from_url(url: str, timeout: int) -> list[dict]:
    r = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; GemoniqSchemaValidator/1.0)"},
        timeout=timeout,
        allow_redirects=True,
    )
    if r.status_code >= 400:
        sys.stderr.write(f"error: HTTP {r.status_code}\n")
        return []
    soup = BeautifulSoup(r.text, "lxml")
    blocks: list[dict] = []
    for s in soup.find_all("script", type="application/ld+json"):
        raw = (s.string or "").strip()
        if not raw:
            continue
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as e:
            blocks.append({"_parse_error": str(e), "_raw": raw[:200]})
            continue
        if isinstance(parsed, list):
            blocks.extend(x for x in parsed if isinstance(x, dict))
        elif isinstance(parsed, dict):
            if "@graph" in parsed and isinstance(parsed["@graph"], list):
                blocks.extend(x for x in parsed["@graph"] if isinstance(x, dict))
            else:
                blocks.append(parsed)
    return blocks


def load_file(path: str) -> list[dict]:
    with open(path) as fh:
        raw = json.load(fh)
    if isinstance(raw, list):
        return [x for x in raw if isinstance(x, dict)]
    if isinstance(raw, dict):
        if "@graph" in raw and isinstance(raw["@graph"], list):
            return [x for x in raw["@graph"] if isinstance(x, dict)]
        return [raw]
    return []


def get_type(block: dict) -> str:
    t = block.get("@type")
    if isinstance(t, list):
        return t[0] if t else ""
    return t or ""


def validate_block(block: dict) -> dict:
    issues: list[str] = []
    warnings: list[str] = []

    if "_parse_error" in block:
        return {"type": "(invalid JSON)", "errors": [block["_parse_error"]], "warnings": []}

    if not block.get("@context"):
        issues.append("missing @context (should be 'https://schema.org')")
    elif "schema.org" not in str(block.get("@context")):
        warnings.append(f"unusual @context: {block.get('@context')}")

    type_ = get_type(block)
    if not type_:
        issues.append("missing @type")
        return {"type": "(unknown)", "errors": issues, "warnings": warnings}

    for f in REQUIRED_FIELDS.get(type_, []):
        if f not in block or block[f] in (None, "", []):
            issues.append(f"missing required field: {f}")

    for f in RECOMMENDED_FIELDS.get(type_, []):
        if f not in block or block[f] in (None, "", []):
            warnings.append(f"missing recommended field: {f}")

    # Type-specific shape checks
    if type_ in ("Article", "NewsArticle", "BlogPosting"):
        author = block.get("author")
        if isinstance(author, str):
            warnings.append("author is a string; prefer {'@type': 'Person', 'name': '...'}")
        if not block.get("dateModified"):
            warnings.append("dateModified missing; AI ranks fresh content higher")

    if type_ == "FAQPage":
        qs = block.get("mainEntity") or []
        if not isinstance(qs, list) or not qs:
            issues.append("FAQPage.mainEntity must be a non-empty list of Question objects")
        else:
            for i, q in enumerate(qs):
                if not isinstance(q, dict):
                    issues.append(f"mainEntity[{i}] is not an object")
                    continue
                if get_type(q) != "Question":
                    warnings.append(f"mainEntity[{i}] @type should be 'Question'")
                if not q.get("name"):
                    issues.append(f"mainEntity[{i}].name missing")
                acc = q.get("acceptedAnswer") or {}
                if not isinstance(acc, dict) or not acc.get("text"):
                    issues.append(f"mainEntity[{i}].acceptedAnswer.text missing")

    if type_ == "HowTo":
        steps = block.get("step") or []
        if not isinstance(steps, list) or not steps:
            issues.append("HowTo.step must be a non-empty list")

    if type_ == "Product":
        offers = block.get("offers")
        if offers and isinstance(offers, dict):
            if not offers.get("price"):
                warnings.append("offers.price missing")
            if not offers.get("priceCurrency"):
                warnings.append("offers.priceCurrency missing")

    return {"type": type_, "errors": issues, "warnings": warnings}


def main() -> int:
    args = parse_args()
    if args.url:
        blocks = extract_blocks_from_url(args.url, args.timeout)
        source = args.url
    else:
        blocks = load_file(args.file)
        source = args.file

    if not blocks:
        print(f"No JSON-LD blocks found at {source}")
        return 1

    print(f"\nSchema validation for {source}")
    print("=" * 72)
    print(f"Found {len(blocks)} JSON-LD block(s)")
    print()

    total_errors = 0
    total_warnings = 0
    for i, b in enumerate(blocks, 1):
        r = validate_block(b)
        status = "OK" if not r["errors"] else "FAIL"
        print(f"[{status}] Block {i}: {r['type']}")
        for e in r["errors"]:
            print(f"    ERROR: {e}")
            total_errors += 1
        for w in r["warnings"]:
            print(f"    warn:  {w}")
            total_warnings += 1
        print()

    print("-" * 72)
    print(f"Summary: {total_errors} error(s), {total_warnings} warning(s)")
    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
