# JSON-LD schema cheatsheet

The five schemas that matter for AEO, with minimum required fields and the fields LLMs actually read. Generate any of these with `scripts/generate_schema.py <type>`.

## Article / BlogPosting / NewsArticle

**Required:** `headline`, `author`, `datePublished`
**Recommended:** `dateModified`, `image`, `publisher`, `description`, `url`

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What is AEO",
  "author": {
    "@type": "Person",
    "name": "Aman",
    "url": "https://gemoniq.com/about"
  },
  "datePublished": "2026-04-01",
  "dateModified": "2026-04-14",
  "url": "https://gemoniq.com/blog/what-is-aeo",
  "description": "AEO explained in 90 seconds.",
  "image": "https://gemoniq.com/covers/aeo.jpg",
  "publisher": {
    "@type": "Organization",
    "name": "Gemoniq",
    "logo": {"@type": "ImageObject", "url": "https://gemoniq.com/logo.png"}
  }
}
```

Do not use `author` as a bare string. Always wrap it as a `Person` object.

## FAQPage

**Required:** `mainEntity` with at least one Question that has an `acceptedAnswer`.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is AEO?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "AEO is the practice of structuring content so LLMs can extract and cite it."
      }
    }
  ]
}
```

Google has walked back rich results for FAQPage on most pages, but AI Overviews and ChatGPT still consume FAQPage data heavily. Keep it.

## HowTo

**Required:** `name`, `step` (list of HowToStep).
**Recommended:** `totalTime` (ISO-8601 duration), `description`.

```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "Rank in AI Overviews",
  "totalTime": "PT30M",
  "step": [
    {"@type": "HowToStep", "position": 1, "text": "Rank top 20 organically"},
    {"@type": "HowToStep", "position": 2, "text": "Open with a direct definition"},
    {"@type": "HowToStep", "position": 3, "text": "Add FAQPage JSON-LD"}
  ]
}
```

Use HowTo whenever the target query is phrased as "how to X".

## Product

**Required:** `name`. **Recommended:** `brand`, `image`, `description`, `offers` with `price` + `priceCurrency`, `aggregateRating`, `review`.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Gemoniq",
  "brand": {"@type": "Brand", "name": "Gemoniq"},
  "description": "AI marketing agency platform",
  "image": "https://gemoniq.com/og.jpg",
  "offers": {
    "@type": "Offer",
    "price": "99",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock",
    "url": "https://gemoniq.com/pricing"
  }
}
```

Product is how you win "best X", "X vs Y", and "X price" queries in AI answers.

## Organization

**Required:** `name`, `url`. **Recommended:** `logo`, `description`, `sameAs`.

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Gemoniq",
  "url": "https://gemoniq.com",
  "logo": "https://gemoniq.com/logo.png",
  "description": "AI-powered marketing agency",
  "sameAs": [
    "https://www.linkedin.com/company/gemoniq",
    "https://x.com/gemoniq",
    "https://github.com/gemoniq"
  ]
}
```

`sameAs` is how you tell LLMs "this brand on this website is the same brand as the one on LinkedIn and X". Without it, the entity resolution is shaky.

## Validation

```
python scripts/validate_schema.py --url https://example.com/page
python scripts/validate_schema.py --file my-schema.json
```

The validator is not exhaustive - it is opinionated toward the fields AI systems actually consume. Pair it with Google's Rich Results Test for a second opinion: https://search.google.com/test/rich-results

## Combining schemas

Use a `@graph` at the top level when a page has multiple schemas:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "Article", "...": "..."},
    {"@type": "FAQPage", "...": "..."},
    {"@type": "Organization", "...": "..."}
  ]
}
```

This is cleaner than multiple `<script>` tags and is what Google recommends.
