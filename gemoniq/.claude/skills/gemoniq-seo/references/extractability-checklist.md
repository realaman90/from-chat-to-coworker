# Extractability checklist (10 points)

This is the checklist `scripts/extractability_score.py` runs. Each check is a single boolean; the score is `passed / 10 * 100`. The checklist is opinionated: a page that passes all ten tends to get cited by AI systems at roughly 3-5x the rate of a page that passes fewer than six.

## 1. Definition block

A direct, "X is a ..." sentence in the first three paragraphs. Heuristics: the phrases ` is a `, ` is an `, ` refers to `, ` means `, ` defined as `, ` is the `. The lead copy must be at least 80 characters.

**Fix:** rewrite the opening to start with a direct definition. Put the adjective stack after, not before.

## 2. Statistics present

At least three numeric data points in the article body: percentages, dollar amounts, or numbers of three or more digits.

**Fix:** cite three real stats, each linked to a primary source (research paper, vendor study, government data). Original stats from your own data beat citing someone else's.

## 3. Outbound citations

At least three external links from inside the main article element. External means `http://` or `https://` to a different host.

**Fix:** link out to primary sources. The old SEO fear of "losing link juice" does not apply here; AI systems reward pages that connect to the wider web.

## 4. Query-matching headings

At least three H2 or H3 elements, and at least one phrased as a natural-language question (starts with how, what, why, when, where, which, is, are, can, should, do, does, or contains `?`).

**Fix:** convert section headings into the exact phrasing from People Also Ask for the target query.

## 5. FAQ block

Either a visible "Frequently Asked Questions" section or a JSON-LD FAQPage block. Both is best.

**Fix:** add an FAQ with 5-8 questions, and wrap it in FAQPage JSON-LD. Use `scripts/generate_schema.py faq` to build the block.

## 6. JSON-LD schema

Any JSON-LD block at all. For a real article you want at minimum `Article` plus `FAQPage`, and `HowTo` or `Product` when applicable.

**Fix:** `scripts/generate_schema.py article` + `faq`, paste into the template.

## 7. Author attribution

Author found in one of: JSON-LD `author`, `<meta name="author">`, or a class containing "author" or "byline".

**Fix:** add a visible byline linked to an author page, and mirror it in JSON-LD as a Person object.

## 8. Freshness signal

Either JSON-LD `dateModified`/`datePublished`, a `meta property=article:modified_time`, or visible "Last updated" / "Updated on" / "Published" text in the body.

**Fix:** add both a visible `Last updated: <date>` near the top and `dateModified` in the Article JSON-LD. Update the date whenever the content changes meaningfully.

## 9. Content depth

At least 800 words inside the main article element. Under 400 words pages rarely get cited for anything except definitional queries.

**Fix:** target 1200-2000 words for guide pages, 600-1000 for FAQs, 2000-3500 for pillar content.

## 10. Comparison table

At least one `<table>` with three or more rows including a `<th>` header row.

**Fix:** add a table for any "X vs Y" or "best of" query. Tables outperform prose for comparison queries by a wide margin.

## Interpreting the score

| Score      | Read                                                   |
|------------|--------------------------------------------------------|
| 90-100     | AI-citation ready. Monitor and maintain.               |
| 70-89      | One or two fixes away from being cited. Ship them.     |
| 50-69      | Structural work needed. Pick the 3 easiest wins first. |
| Below 50   | Rewrite before worrying about anything else.           |
