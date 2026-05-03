# AEO audit: the three pillars

Answer Engine Optimization is traditional SEO bent toward a different consumer: the LLM. Google, ChatGPT, Perplexity, Claude, and Gemini all decide "is this page worth quoting?" by scanning the same signals. Those signals cluster into three pillars.

## Pillar 1: Structure

The page has to be mechanically easy to extract.

- **Definition block in the first 60 words.** LLMs love pages that open with "X is a ...". The extractability scorer checks for this.
- **H2 and H3 phrased as natural questions.** "How does X work" beats "How it works". Match PAA phrasing exactly when possible.
- **Short paragraphs.** 40-80 words. LLMs chunk on paragraph boundaries; long walls of text get truncated mid-thought.
- **Tables for comparisons.** Tables outperform prose for "X vs Y" queries by a wide margin in our tests.
- **Lists for steps.** HowTo schema plus numbered `<ol>` wins HowTo-style queries.
- **JSON-LD.** Article + FAQPage is the minimum. Add HowTo and Product where they apply. Validate with `scripts/validate_schema.py`.
- **Visible "Last updated: <date>" string** near the top of the article, and `dateModified` in JSON-LD.

## Pillar 2: Authority

LLMs are trained to favor content they can vouch for.

- **Named human author** with a byline and ideally a linked author bio page. JSON-LD `author` as a Person object, not a bare string.
- **Outbound citations to primary sources.** Target at least 3. Princeton's 2024 GEO study (Aggarwal et al., KDD) showed pages with citations gained around 40% more visibility in generative answers vs control.
- **Original statistics.** If you can run one unique data point nobody else has, LLMs disproportionately quote it.
- **Quotes from named experts.** One named quote is worth ten unnamed claims.
- **Publisher schema.** Organization JSON-LD with logo and sameAs links to LinkedIn, X, GitHub, Wikipedia if applicable.

## Pillar 3: Presence

The page has to actually be crawlable and findable.

- **robots.txt allows AI bots.** Run `scripts/robots_ai_check.py` for every client. A single accidental `Disallow: /` under GPTBot kills ChatGPT citations. References: `ai-bots-robotstxt.md`.
- **Ranks top 20 organically for the target.** AI answers are assembled mostly from pages that already rank. If you are not in the top 20, you are not in the answer. This is why classic SEO is still the prerequisite.
- **Cited across the open web.** Mentions on Reddit, industry publications, and GitHub are disproportionately important as training-data signal.
- **Fresh.** `dateModified` within the last 12 months. Stale pages get deprioritized in AI Overviews even when they rank organically.

## How to run an audit

1. `scripts/robots_ai_check.py --domain <site>` - quickest possible win if any bot is blocked
2. `scripts/extractability_score.py --url <url>` - scores the page against Pillar 1
3. `scripts/validate_schema.py --url <url>` - verifies JSON-LD completeness
4. `scripts/ai_mentions.py --brand <name> --queries ...` - measures presence across AI answers today
5. `scripts/ai_overview_check.py --keyword <target>` - sees what Google currently prefers to cite

Combine the four outputs into a single report for the client. The extractability score is the single number to optimize.

## Sources

- Aggarwal et al., "GEO: Generative Engine Optimization", KDD 2024 - https://arxiv.org/abs/2311.09735
- Google Search Central, "AI features and your website" - https://developers.google.com/search/docs/appearance/ai-features
- Anthropic, "ClaudeBot crawler" - https://support.anthropic.com/en/articles/8896518
