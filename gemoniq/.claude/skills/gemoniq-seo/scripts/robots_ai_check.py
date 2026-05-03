#!/usr/bin/env python3
"""Check whether a site's robots.txt blocks AI crawlers.

AI systems can only cite pages they are allowed to crawl. A single accidental
Disallow line in robots.txt can remove a brand from ChatGPT, Perplexity,
Claude, and Google AI Overviews. This script fetches the robots.txt for a
domain and flags any rule that blocks a known AI user-agent.

Usage:
    python robots_ai_check.py --domain gemoniq.com
    python robots_ai_check.py --url https://example.com/robots.txt --output robots.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from urllib.parse import urlparse


def _ensure(pkg: str, import_name: str | None = None) -> None:
    name = import_name or pkg
    try:
        __import__(name)
        return
    except ImportError:
        pass
    sys.stderr.write(f"[robots_ai_check] installing missing dep: {pkg}\n")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "-q", pkg],
        stdout=sys.stderr,
        stderr=sys.stderr,
    )


_ensure("requests")

import requests  # noqa: E402


# Known AI / LLM crawler user-agents. Keep in sync with references/ai-bots-robotstxt.md
AI_BOTS: dict[str, str] = {
    "GPTBot": "OpenAI training crawler (ChatGPT)",
    "ChatGPT-User": "OpenAI browse / tool-use fetcher",
    "OAI-SearchBot": "OpenAI ChatGPT Search index",
    "ClaudeBot": "Anthropic training + search crawler",
    "Claude-Web": "Anthropic legacy web fetcher",
    "anthropic-ai": "Anthropic legacy user-agent",
    "PerplexityBot": "Perplexity search index",
    "Perplexity-User": "Perplexity live-fetch on user query",
    "Google-Extended": "Google Gemini / Bard training opt-out token",
    "Googlebot": "Google search + AI Overviews (blocking kills AIO)",
    "Bingbot": "Bing + Copilot (blocking kills Copilot answers)",
    "CCBot": "Common Crawl (feeds most open LLMs)",
    "Applebot-Extended": "Apple Intelligence training opt-out token",
    "Bytespider": "ByteDance / Doubao crawler",
    "Diffbot": "Diffbot knowledge-graph crawler",
    "FacebookBot": "Meta AI crawler",
    "Meta-ExternalAgent": "Meta AI agent fetcher",
    "cohere-ai": "Cohere training crawler",
    "YouBot": "You.com search index",
}


USER_AGENT = "Mozilla/5.0 (compatible; GemoniqRobotsCheck/1.0; +https://gemoniq.com/skills)"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--domain", help="Bare domain, e.g. gemoniq.com")
    g.add_argument("--url", help="Full robots.txt URL")
    p.add_argument("--timeout", type=int, default=15)
    p.add_argument("--output", help="JSON output file")
    return p.parse_args()


def robots_url(domain: str | None, url: str | None) -> str:
    if url:
        return url
    d = (domain or "").strip()
    if not d:
        raise ValueError("empty domain")
    if "://" not in d:
        d = "https://" + d
    parsed = urlparse(d)
    return f"{parsed.scheme}://{parsed.netloc}/robots.txt"


def fetch_robots(url: str, timeout: int) -> tuple[str, int]:
    r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout, allow_redirects=True)
    return r.text, r.status_code


def parse_robots(text: str) -> list[dict]:
    """Return a list of groups: [{'agents': [...], 'disallow': [...], 'allow': [...]}]."""
    groups: list[dict] = []
    current: dict | None = None
    pending_agents: list[str] = []
    last_was_agent = False

    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            last_was_agent = False
            continue
        if ":" not in line:
            continue
        field, _, value = line.partition(":")
        field = field.strip().lower()
        value = value.strip()

        if field == "user-agent":
            if not last_was_agent:
                # Starting a new group
                if pending_agents:
                    current = {"agents": pending_agents, "disallow": [], "allow": []}
                    groups.append(current)
                pending_agents = [value]
            else:
                pending_agents.append(value)
            last_was_agent = True
            continue

        last_was_agent = False
        # If we have pending agents and no current group yet, open it
        if pending_agents and (current is None or current["agents"] is not pending_agents):
            current = {"agents": pending_agents, "disallow": [], "allow": []}
            groups.append(current)
            pending_agents = pending_agents  # keep reference
        if current is None:
            continue
        if field == "disallow":
            current["disallow"].append(value)
        elif field == "allow":
            current["allow"].append(value)

    # Flush trailing agent-only group (no rules) so we still record it
    if pending_agents and (not groups or groups[-1]["agents"] is not pending_agents):
        groups.append({"agents": pending_agents, "disallow": [], "allow": []})

    return groups


def evaluate(groups: list[dict]) -> dict:
    """Per-bot verdict: allowed / blocked / partial."""
    # Build agent -> rules map (case-insensitive). Wildcard '*' is a fallback.
    rules_by_agent: dict[str, dict] = {}
    for g in groups:
        for a in g["agents"]:
            key = a.strip()
            if not key:
                continue
            rules_by_agent.setdefault(key, {"disallow": [], "allow": []})
            rules_by_agent[key]["disallow"].extend(g["disallow"])
            rules_by_agent[key]["allow"].extend(g["allow"])

    def lookup(bot: str) -> dict:
        # Case-insensitive exact match, else fall back to '*'
        for k, v in rules_by_agent.items():
            if k.lower() == bot.lower():
                return v
        return rules_by_agent.get("*", {"disallow": [], "allow": []})

    report: dict[str, dict] = {}
    for bot, desc in AI_BOTS.items():
        rules = lookup(bot)
        disallow = [d for d in rules["disallow"] if d != ""]
        allow_all = "" in rules["disallow"]  # "Disallow:" with empty value = allow all
        full_block = "/" in disallow and not rules["allow"]
        if full_block:
            status = "blocked"
        elif disallow:
            status = "partial"
        elif allow_all or not rules["disallow"]:
            status = "allowed"
        else:
            status = "allowed"
        report[bot] = {
            "description": desc,
            "status": status,
            "disallow": disallow,
            "allow": rules["allow"],
            "matched_explicit_rule": any(
                k.lower() == bot.lower() for k in rules_by_agent.keys()
            ),
        }
    return report


def main() -> int:
    args = parse_args()
    try:
        url = robots_url(args.domain, args.url)
    except ValueError as e:
        sys.stderr.write(f"error: {e}\n")
        return 1

    try:
        text, status = fetch_robots(url, args.timeout)
    except Exception as e:
        sys.stderr.write(f"error: fetch failed for {url}: {e}\n")
        return 1

    if status == 404:
        # No robots.txt = everything allowed by default
        print(f"No robots.txt at {url} (HTTP 404). All AI crawlers allowed by default.")
        report = {bot: {"description": d, "status": "allowed", "disallow": [], "allow": [], "matched_explicit_rule": False} for bot, d in AI_BOTS.items()}
        output = {"robots_url": url, "http_status": status, "report": report}
    elif status >= 400:
        sys.stderr.write(f"error: HTTP {status} fetching {url}\n")
        return 1
    else:
        groups = parse_robots(text)
        report = evaluate(groups)
        output = {"robots_url": url, "http_status": status, "groups": groups, "report": report}

    if args.output:
        with open(args.output, "w") as fh:
            json.dump(output, fh, indent=2)
        print(f"wrote robots AI report to {args.output}")

    print(f"\nrobots.txt: {url}")
    print("=" * 72)
    blocked = [b for b, r in report.items() if r["status"] == "blocked"]
    partial = [b for b, r in report.items() if r["status"] == "partial"]
    allowed = [b for b, r in report.items() if r["status"] == "allowed"]

    print(f"{'BOT':<24} {'STATUS':<10} NOTE")
    print("-" * 72)
    for bot, r in report.items():
        tag = r["status"].upper()
        note = r["description"]
        if r["disallow"]:
            note += f"  (Disallow: {', '.join(r['disallow'][:3])})"
        print(f"{bot:<24} {tag:<10} {note}")

    print()
    if blocked:
        print(f"BLOCKED ({len(blocked)}): {', '.join(blocked)}")
        print("  These AI systems cannot crawl or cite the site at all.")
    if partial:
        print(f"PARTIAL ({len(partial)}): {', '.join(partial)}")
        print("  Some paths are disallowed. Review per-bot rules above.")
    if not blocked and not partial:
        print(f"All {len(allowed)} tracked AI crawlers are allowed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
