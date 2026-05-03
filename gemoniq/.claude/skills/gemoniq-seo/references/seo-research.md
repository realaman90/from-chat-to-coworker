# SEO research methodology

Classic keyword + SERP research still powers everything AEO does. An AI answer is rebuilt from the pages that already rank, so "does it rank?" is the gate before "is it cited?".

## Three data pulls, in order

1. **Keyword expansion** - start from a seed and generate a candidate list.
   - Script: `scripts/keyword_research.py` (DataForSEO Labs `keyword_ideas`)
   - Optional second pass: `scripts/related_keywords.py` for the graph-style expansion Google uses internally
2. **Competitor gap** - what your top rivals rank for that you do not.
   - Script: `scripts/competitor_gap.py` (DataForSEO Labs `domain_intersection` with `intersections: false`)
3. **SERP inspection** - for every serious target, look at the live SERP.
   - Script: `scripts/serp_analysis.py` (DataForSEO SERP `google/organic/live/advanced`)

## Filtering rules that actually matter

- **Minimum volume**: default 50/mo for EN markets, 20/mo for Nordics. Below that the query rarely has enough variety to feed an AI answer.
- **Intent check**: drop navigational queries ("gemoniq login") and pure transactional queries that never trigger AI Overviews.
- **Difficulty vs authority**: if the top 10 for a query is all DR 80+ publications and you are a new domain, move on unless you have an unusually strong asset.
- **SERP features**: a query that already has an AI Overview plus a People Also Ask plus a featured snippet is a high-value target - those are the queries AI systems over-index on.

## Mapping intent to content format

| Intent signal                       | Format that wins                       |
|-------------------------------------|----------------------------------------|
| "what is", "define", "meaning"      | Definition block + H2 outline          |
| "best", "top", "vs"                 | Comparison table + criteria section    |
| "how to", "steps", "guide"          | HowTo schema + numbered steps          |
| "price", "cost", "pricing"          | Table with tiers + FAQPage             |
| "is X worth it", "review"           | Pros/cons + verdict block              |
| "near me", "in [city]"              | LocalBusiness schema + service list    |

## When to stop researching and start writing

Stop when you have:
- 1 primary keyword (the target)
- 3-5 secondary keywords (headings)
- 5-10 PAA questions (FAQ fodder)
- 3 organic competitors whose structure you can outdo
- 1 named AI Overview to beat (if present)

Everything past that is diminishing returns.
