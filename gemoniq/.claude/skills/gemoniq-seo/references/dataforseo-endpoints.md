# DataForSEO endpoints used by this skill

All endpoints are the "live" variants so results come back in one round trip. Sandbox endpoints are not used.

| Purpose                     | Script                    | Endpoint                                                     | Approx cost |
|-----------------------------|---------------------------|--------------------------------------------------------------|-------------|
| Keyword expansion           | `keyword_research.py`     | `/v3/dataforseo_labs/google/keyword_ideas/live`              | $0.01-0.05  |
| Related keyword graph       | `related_keywords.py`     | `/v3/dataforseo_labs/google/related_keywords/live`           | $0.01-0.05  |
| Competitor gap              | `competitor_gap.py`       | `/v3/dataforseo_labs/google/domain_intersection/live`        | $0.02-0.10  |
| Live SERP inspection        | `serp_analysis.py`        | `/v3/serp/google/organic/live/advanced`                      | $0.002      |
| AI Overview inspection      | `ai_overview_check.py`    | `/v3/serp/google/organic/live/advanced`                      | $0.002      |
| AI Mode answers             | `ai_mentions.py`          | `/v3/serp/google/ai_mode/live/advanced` (fallback to organic)| $0.005      |
| Brief generation            | `generate_brief.py`       | SERP + related_keywords combined                             | $0.01-0.06  |

Costs are from DataForSEO's public pricing page at time of writing. The "advanced" flavor of SERP is required to get People Also Ask, related searches, and AI Overview blocks in one response.

## Common parameters

Every endpoint accepts:

- `keyword` - the query string (Labs also accepts `keywords` for batch)
- `location_name` - English location name, e.g. "United States", "Sweden"
- `language_code` - ISO-639-1, e.g. "en", "sv"
- `device` - "desktop" or "mobile" (SERP only)
- `depth` - number of results (SERP) or expansion depth (Labs related_keywords)

## Why "advanced" SERP is worth it

The "regular" SERP endpoint returns ten organic results and nothing else. The "advanced" variant returns every block Google renders: AI Overview, PAA, related searches, featured snippet, knowledge panel, images, videos, top stories, site links. For AEO work you need all of it.

## Auth

HTTP Basic with `login:password`. The shared helper (`scripts/_dataforseo.py`) reads credentials from, in order:

1. CLI flags `--login` / `--password`
2. Env vars `DATAFORSEO_LOGIN` / `DATAFORSEO_PASSWORD`
3. `.secrets.json` in the skill dir: `{"login": "...", "password": "..."}`

See `setup.py --help` at the repo root for the interactive installer.

## Rate limits

DataForSEO documents a default limit of 2000 API calls per minute per account. This skill never approaches that. If you batch-run briefs, still sleep 1s between calls as a courtesy.

## Error handling

The helper wraps every response and raises `DataForSEOError` on:
- HTTP != 200
- Top-level `status_code != 20000`
- Empty `tasks[0].result`

Scripts call `die(str(e))` on error and exit non-zero, which is the behaviour you want inside a Claude container.
