# Workflows

Three end-to-end flows that combine the scripts. Claude should pick one based on what the user asked, or chain multiple.

## Workflow A: Full AEO audit of a live page

**Use when:** "audit this page", "why isn't X getting cited", "what should I fix on <url>".

```bash
# 1. Are AI bots even allowed?
python scripts/robots_ai_check.py --domain example.com --output robots.json

# 2. Does the page score well on the 10-point extractability checklist?
python scripts/extractability_score.py --url https://example.com/blog/post --output score.json

# 3. Is the JSON-LD valid and complete?
python scripts/validate_schema.py --url https://example.com/blog/post

# 4. Is the brand actually cited today across queries?
python scripts/ai_mentions.py \
  --brand "Example" \
  --queries "best example tool" "example vs competitor" "what is example" \
  --competitors "Competitor A" "Competitor B" \
  --output mentions.json
```

Combine the four JSON outputs into a single client report. The extractability score is the headline number.

## Workflow B: Content brief for a single target keyword

**Use when:** "write me a brief for X", "plan a post about Y", "we want to rank for Z".

```bash
# 1. See what Google currently shows
python scripts/serp_analysis.py --keyword "ai seo agency" --output serp.json

# 2. Is there an AI Overview to beat?
python scripts/ai_overview_check.py --keyword "ai seo agency" --output aio.json

# 3. Generate the brief (this internally pulls SERP + related keywords)
python scripts/generate_brief.py --keyword "ai seo agency" --output brief.md

# 4. Pre-build the JSON-LD blocks the writer will paste in
python scripts/generate_schema.py article \
  --title "What is an AI SEO agency" \
  --author "Aman" \
  --date 2026-04-14 \
  --url https://gemoniq.com/blog/ai-seo-agency \
  --output article-schema.html
```

## Workflow C: Keyword discovery for a new topic cluster

**Use when:** "we want to build a cluster around X", "give me keywords for Y", "what should we target".

```bash
# 1. Seed expansion
python scripts/keyword_research.py --seed "content marketing" --limit 200 --min-volume 50 --output keywords.csv

# 2. Related graph (catches what seed expansion misses)
python scripts/related_keywords.py --seed "content marketing" --depth 2 --limit 100 --output related.csv

# 3. Competitor gap (what your rival ranks for that you do not)
python scripts/competitor_gap.py \
  --domain gemoniq.com \
  --competitor hubspot.com \
  --limit 200 \
  --max-position 20 \
  --output gap.csv
```

Merge the three CSVs, dedupe, sort by volume, and cluster into topics.

## Workflow D: Schema generation and validation

**Use when:** "give me FAQPage schema for these questions", "validate this page's JSON-LD".

```bash
# Generate
python scripts/generate_schema.py faq \
  --qa "What is AEO?::Answer Engine Optimization is ..." \
       "Why does it matter?::Because AI answers now mediate ..." \
  --output faq.html

# Validate (URL or file)
python scripts/validate_schema.py --url https://example.com/faq
python scripts/validate_schema.py --file faq.html.json
```

## Workflow E: Why isn't my brand cited?

**Use when:** the user is frustrated that their brand doesn't show up in ChatGPT / Claude / Perplexity answers for obvious queries.

```bash
# 1. Measure the problem
python scripts/ai_mentions.py --brand "Acme" --queries "crm for agencies" "best agency crm" "acme vs hubspot"

# 2. Check the blocker - is the site even crawlable?
python scripts/robots_ai_check.py --domain acme.com

# 3. Check the landing page that SHOULD be cited
python scripts/extractability_score.py --url https://acme.com/agency-crm
python scripts/validate_schema.py --url https://acme.com/agency-crm

# 4. Look at what IS getting cited for the target query
python scripts/ai_overview_check.py --keyword "crm for agencies"
```

The diagnosis is almost always one of three things:
1. Bots blocked in robots.txt (fixable in minutes)
2. Low extractability score on the landing page (fixable in a week)
3. Not ranking top 20 organically for the target (fixable in a quarter)

Run workflows A-C in that priority order for any new client.
