# AI bots in robots.txt

If you block an AI crawler, you disappear from that platform's answers. This is the most common and most fixable AEO failure. Run `scripts/robots_ai_check.py --domain <site>` before any other audit step.

## The bots to allow (unless you have a deliberate reason not to)

| User-agent            | Owner       | What it feeds                                   | Blocking kills               |
|-----------------------|-------------|-------------------------------------------------|------------------------------|
| `GPTBot`              | OpenAI      | ChatGPT training data                           | Long-term ChatGPT citations  |
| `ChatGPT-User`        | OpenAI      | ChatGPT browse / tool fetches on user queries   | Live ChatGPT answers today   |
| `OAI-SearchBot`       | OpenAI      | ChatGPT Search index                            | ChatGPT Search results       |
| `ClaudeBot`           | Anthropic   | Claude training + search                        | Claude citations             |
| `Claude-Web`          | Anthropic   | Legacy Anthropic fetcher                        | Older Claude tool-use        |
| `anthropic-ai`        | Anthropic   | Legacy user-agent                               | Older Anthropic crawls       |
| `PerplexityBot`       | Perplexity  | Perplexity search index                         | Perplexity answers           |
| `Perplexity-User`     | Perplexity  | Perplexity on-demand fetch per user query       | Live Perplexity answers      |
| `Google-Extended`     | Google      | Gemini / Bard training opt-out token            | Gemini-based answers         |
| `Googlebot`           | Google      | Google search + AI Overviews                    | AI Overviews (and all SEO)   |
| `Bingbot`             | Microsoft   | Bing + Copilot                                  | Copilot answers              |
| `CCBot`               | Common Crawl| Feeds most open-source LLMs                     | Open LLM training signal     |
| `Applebot-Extended`   | Apple       | Apple Intelligence training opt-out token       | Apple Intelligence           |
| `Bytespider`          | ByteDance   | Doubao / TikTok AI                              | Chinese AI answers           |
| `Meta-ExternalAgent`  | Meta        | Meta AI agent fetcher                           | Meta AI citations            |
| `cohere-ai`           | Cohere      | Cohere training                                 | Cohere-based tools           |

## Notes on the "opt-out tokens"

`Google-Extended` and `Applebot-Extended` are not real crawlers. They are tokens that exist solely so you can block AI training without blocking the regular search crawl. If you have `Disallow: /` under `Google-Extended`, Googlebot will still crawl you for search, but your content will not be used to train or answer Gemini. That is almost never what a brand wants.

## The default-safe block

If you want the safest-for-AEO starting point, do this in robots.txt:

```
User-agent: *
Allow: /

# Block only what you actually need to hide (admin, checkout, drafts)
User-agent: *
Disallow: /admin
Disallow: /checkout
Disallow: /drafts/
```

Do not include any `Disallow:` directives under `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, or `Applebot-Extended` unless you have an explicit legal or brand reason.

## Verification

```
python scripts/robots_ai_check.py --domain yourdomain.com
```

The script prints one line per tracked bot with a status of `allowed`, `partial`, or `blocked`, plus any explicit Disallow rules that matched.

## Sources

- OpenAI, "GPTBot" - https://platform.openai.com/docs/gptbot
- Anthropic, "Does Anthropic crawl data?" - https://support.anthropic.com/en/articles/8896518
- Google, "Google-Extended" - https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers
- Perplexity, "PerplexityBot" - https://docs.perplexity.ai/guides/bots
- Apple, "Applebot" - https://support.apple.com/en-us/119829
