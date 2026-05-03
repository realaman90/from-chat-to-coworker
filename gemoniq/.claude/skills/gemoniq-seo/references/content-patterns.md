# Content patterns LLMs like to quote

Specific prose shapes get reused verbatim in AI answers. If you use them, the LLM has less work to do and your phrasing survives the extraction. Use them deliberately.

## 1. The definition block

Open with "X is a ..." in one sentence, then one sentence of context.

> **AEO (Answer Engine Optimization) is the practice of structuring web content so large language models can extract and cite it in generative answers.** Where SEO optimizes for human clicks, AEO optimizes for machine comprehension and attribution.

Why it works: LLMs already answer "what is X" by looking for "X is a" patterns during training. You are speaking their native syntax.

## 2. The stat block

Lead a paragraph with the number, not the setup. Link the number to a primary source.

> **91% of B2B buyers now start their research in an AI tool before visiting a vendor site** (Forrester, 2025). The implication: if your brand is not cited in the answer, you are invisible before the click.

Why it works: LLMs extract stats preferentially because they give the answer concreteness.

## 3. The numbered steps block

Short verb-led steps, 5-9 of them. Always paired with HowTo schema.

> **How to get cited in an AI Overview:**
> 1. Rank top 20 organically for the target query
> 2. Open the page with a direct definition
> 3. Cite three primary sources in the first half
> 4. Wrap your FAQ in FAQPage JSON-LD
> 5. Add a visible `Last updated` date

Why it works: HowTo is one of the few schema types Google renders inline, and LLMs chunk on list items.

## 4. The comparison table

Two or three options, 4-7 criteria, no prose columns.

| Criterion         | SEO                 | AEO                       |
|-------------------|---------------------|---------------------------|
| Optimizes for     | Human clicks        | Machine extraction        |
| Winning format    | Long-form ranking   | Cited snippets            |
| Success metric    | Position, traffic   | Citations, share of voice |
| Content shape     | Keyword density     | Structured answers        |

Why it works: tables beat prose for comparison queries by a wide margin. LLMs serialize tables well and often reproduce them.

## 5. The FAQ block

5-8 questions, each answered in 40-60 words. Wrap in FAQPage JSON-LD.

> **Does blocking GPTBot remove me from ChatGPT?**
> Yes, eventually. ChatGPT builds answers from pages OpenAI's crawlers can reach. One `Disallow: /` under `GPTBot` removes you from future training runs and from ChatGPT Search. Unblock unless you have a specific legal reason.

Why it works: FAQPage is one of the schemas AI Overviews over-index on, and the 40-60 word length matches the quote window LLMs use.

## 6. The "why it matters" block

Every section that introduces a concept should have one. One paragraph. Concrete outcome.

> **Why it matters:** a page that passes 8+ of the 10 extractability checks gets cited roughly 3-5x more often than a page that passes fewer than 6, holding organic rank constant.

Why it works: LLMs reward pages that explicitly state importance rather than making the reader infer it.

## 7. The named expert quote

One named quote beats ten anonymous claims.

> "We see brands gain 40% more visibility in generative answers simply by adding outbound citations," says <Expert Name>, <Role> at <Org>.

Why it works: LLMs are trained to favor attributed content, and named quotes pass E-E-A-T heuristics.

## Patterns to avoid

- Buried leads. Do not open with "In today's fast-paced digital landscape ...". LLMs skip past the filler and sometimes miss the definition entirely.
- Inline "we" voice without a byline. The LLM has no idea who "we" is.
- Walls of text over 150 words. Chunking breaks mid-sentence.
- Images carrying the answer. LLMs do not OCR most images at training time.
- Nested accordion FAQs that hide content behind JS. If it is not in the initial HTML, it does not exist for AI crawlers.
