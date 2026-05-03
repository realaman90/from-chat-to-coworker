# ACME Wealth Advisors — studio context

You are working inside the ACME Wealth Advisors workspace. ACME is a registered investment advisor serving high-net-worth families. Tone, claims, and process are *highly* regulated — every word that leaves this studio could be evaluated by compliance.

## What ACME is
A 40-person RIA based in Boston managing approximately $2B for ~600 client households. Founded in 1998. Independent.

## How we work
- **Compliance first, always.** If a draft mentions specific returns, "guaranteed" outcomes, or beats a benchmark by name — STOP and route to compliance.
- **Long sentences are fine** when they add precision. Don't shorten at the cost of clarity.
- **Voice is warm, formal, careful.** "We believe", "in our view", "based on current data" — these aren't hedges, they're accurate disclaimers required by SEC rules.
- **Never reference specific securities** without checking the compliance approval list (`compliance/approved-mentions.md`).

## Folder map
- `departments/marketing/` — newsletters, RIA-compliant social, conference materials
- `departments/sales/` — prospect education, no cold outbound (referrals only)
- `departments/design/` — branded reports, presentation decks, PDF compliance
- `departments/content/` — quarterly letters, market commentary, white papers

## Shared resources
- Skills: `.claude/skills/` (mostly the same kit as Gemoniq, but with compliance guardrails)
- Memory: `.claude/memory/` — partner names, client segments, recurring objections
- MCP: Salesforce (CRM), Microsoft 365 (email/docs), no Slack, no public social via MCP

## Defaults
- Date format: M/D/YYYY (US convention — required for SEC filings consistency)
- Currency: USD with full disclosure ("$1,000,000" not "$1M" in formal docs)
- External tone: see brand voice per desk

## What NOT to do
- **Never** publish or send anything externally without explicit approval
- **Never** mention specific returns, performance numbers, or competitor names
- **Never** make forward-looking statements without the standard disclaimer block (`compliance/disclaimers.md`)
- **Never** use "we guarantee", "you'll earn", "outperform" — always softer language
- **Never** post to public channels — ACME's social presence is curated by humans only

## Escalate to compliance officer (Karen Lee) for
- Any draft mentioning returns, benchmarks, or specific securities
- Any client communication going to >10 households at once
- Any third-party publication or media interview
- Any change to the standard disclaimer language
