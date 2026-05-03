#!/usr/bin/env python3
"""Generate JSON-LD structured data blocks.

Supports the five schema types that move the needle for AEO: Article,
FAQPage, HowTo, Product, and Organization. Output is a valid JSON-LD script
block you can paste into the <head> of a page.

Usage:
    python generate_schema.py article --title "What is AEO" --author "Aman" --url https://ex.com/a --date 2026-04-14
    python generate_schema.py faq --qa "What is AEO?::Answer Engine Optimization..." "Why does it matter?::Because..."
    python generate_schema.py howto --name "Rank in AI Overviews" --step "Write a definition" --step "Add stats"
    python generate_schema.py product --name "Gemoniq" --brand "Gemoniq" --price 99 --currency USD
    python generate_schema.py organization --name "Gemoniq" --url https://gemoniq.com --logo https://.../logo.png
"""
from __future__ import annotations

import argparse
import json
import sys


def _wrap(block: dict) -> str:
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(block, indent=2, ensure_ascii=False)
        + "\n</script>"
    )


def build_article(args) -> dict:
    obj = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": args.title,
        "author": {"@type": "Person", "name": args.author},
        "datePublished": args.date,
        "dateModified": args.modified or args.date,
        "url": args.url,
    }
    if args.description:
        obj["description"] = args.description
    if args.image:
        obj["image"] = args.image
    if args.publisher:
        obj["publisher"] = {"@type": "Organization", "name": args.publisher}
        if args.publisher_logo:
            obj["publisher"]["logo"] = {"@type": "ImageObject", "url": args.publisher_logo}
    return obj


def build_faq(args) -> dict:
    qa_pairs = []
    for raw in args.qa:
        if "::" not in raw:
            sys.stderr.write(f"warn: skipping qa (missing '::' separator): {raw}\n")
            continue
        q, a = raw.split("::", 1)
        qa_pairs.append({
            "@type": "Question",
            "name": q.strip(),
            "acceptedAnswer": {"@type": "Answer", "text": a.strip()},
        })
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": qa_pairs,
    }


def build_howto(args) -> dict:
    steps = [
        {"@type": "HowToStep", "position": i + 1, "text": s}
        for i, s in enumerate(args.step)
    ]
    obj = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": args.name,
        "step": steps,
    }
    if args.description:
        obj["description"] = args.description
    if args.total_time:
        obj["totalTime"] = args.total_time
    return obj


def build_product(args) -> dict:
    obj = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": args.name,
        "brand": {"@type": "Brand", "name": args.brand or args.name},
    }
    if args.description:
        obj["description"] = args.description
    if args.image:
        obj["image"] = args.image
    if args.price is not None:
        obj["offers"] = {
            "@type": "Offer",
            "price": str(args.price),
            "priceCurrency": args.currency or "USD",
            "availability": "https://schema.org/InStock",
        }
        if args.url:
            obj["offers"]["url"] = args.url
    return obj


def build_organization(args) -> dict:
    obj = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": args.name,
        "url": args.url,
    }
    if args.logo:
        obj["logo"] = args.logo
    if args.description:
        obj["description"] = args.description
    if args.same_as:
        obj["sameAs"] = args.same_as
    return obj


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--output", help="Write wrapped <script> block to this file")
    p.add_argument("--raw", action="store_true", help="Emit bare JSON instead of <script> wrapper")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("article")
    a.add_argument("--title", required=True)
    a.add_argument("--author", required=True)
    a.add_argument("--date", required=True, help="ISO date, e.g. 2026-04-14")
    a.add_argument("--modified")
    a.add_argument("--url", required=True)
    a.add_argument("--description")
    a.add_argument("--image")
    a.add_argument("--publisher")
    a.add_argument("--publisher-logo")

    f = sub.add_parser("faq")
    f.add_argument("--qa", nargs="+", required=True, help="Q::A pairs separated by '::'")

    h = sub.add_parser("howto")
    h.add_argument("--name", required=True)
    h.add_argument("--step", action="append", required=True)
    h.add_argument("--description")
    h.add_argument("--total-time", help="ISO-8601 duration, e.g. PT30M")

    pr = sub.add_parser("product")
    pr.add_argument("--name", required=True)
    pr.add_argument("--brand")
    pr.add_argument("--description")
    pr.add_argument("--image")
    pr.add_argument("--price", type=float)
    pr.add_argument("--currency")
    pr.add_argument("--url")

    o = sub.add_parser("organization")
    o.add_argument("--name", required=True)
    o.add_argument("--url", required=True)
    o.add_argument("--logo")
    o.add_argument("--description")
    o.add_argument("--same-as", nargs="*", default=[])

    return p.parse_args()


BUILDERS = {
    "article": build_article,
    "faq": build_faq,
    "howto": build_howto,
    "product": build_product,
    "organization": build_organization,
}


def main() -> int:
    args = parse_args()
    builder = BUILDERS[args.cmd]
    block = builder(args)
    output = json.dumps(block, indent=2, ensure_ascii=False) if args.raw else _wrap(block)

    if args.output:
        with open(args.output, "w") as fh:
            fh.write(output + "\n")
        print(f"wrote {args.cmd} JSON-LD to {args.output}")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
