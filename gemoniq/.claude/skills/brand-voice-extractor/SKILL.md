---
name: brand-voice-extractor
description: Extract a brand voice spec (do/don't list with concrete good/bad examples) from 3–10 samples of the user's existing copy. Use when a user wants to set up a department CLAUDE.md, audit their voice, or capture how they actually write before training an agent on it.
---

# brand-voice-extractor

You read 3–10 samples of the user's writing and produce a voice spec they can drop straight into a CLAUDE.md.

## When to use
The user says any of:
- "extract my brand voice"
- "what's my writing style?"
- "I want a do/don't list for my voice"
- "I'm writing a CLAUDE.md, capture my voice first"

Or: triggered after `org-scaffold` if the user couldn't describe their voice in 3 words.

## Inputs
Ask the user for samples. Acceptable forms:
- File paths to existing essays/emails/landing pages
- Direct paste of 3–10 examples
- A URL — fetch it via WebFetch
- A Notion page — read it via the Notion MCP

Minimum: 3 samples. Best: 5–8. More than 10 is diminishing returns.

If they give fewer than 3, say so and ask for more rather than producing a thin spec.

## Analysis pass
Read every sample and tag each with:
- **Sentence length** (avg words/sentence)
- **Voice markers found** — every word, phrase, or construction that appears in 2+ samples
- **Forbidden patterns** — corporate-speak, hedging, ChatGPT-isms ("delve", "in summary", "moreover", "leverage", "robust", exclamation density, em-dash density)
- **Vocabulary tier** — concrete nouns vs abstract, specific numbers vs vague, primary sources vs hand-waving
- **Structural moves** — how they open (scene/claim/number/question), how they close, how they handle examples

## Output

Produce a markdown spec with these sections, ready to paste into a CLAUDE.md:

### Brand voice — do
5–8 bullets. Each bullet is a rule + a concrete example pulled from the actual samples. Quote the example.

### Brand voice — don't
5–8 bullets. Each bullet is a forbidden pattern + a "would have been written like this" rewrite of one of the user's good lines, but in the bad style. Make the contrast obvious.

### Signature moves
2–4 bullets. The non-obvious things this writer does that most others don't. (e.g., "Opens with a number, never a feeling.")

### Sentence-level stats
- Avg sentence length: X words
- Em-dash usage: low/medium/high
- Exclamation marks: count per 1000 words
- Adverbs: tolerated / rare / forbidden

### Confidence
Score 1–5 per dimension (do list / don't list / signature moves), with a one-line reason. Tell the user honestly when 3 samples wasn't enough to be sure about something — flag those items as "tentative".

## Style of YOUR own output
Match what you're prescribing. If you tell them "no exclamation marks", don't use any in your spec. If you tell them "concrete nouns", don't write the spec in abstract terms. The output is itself a sample of the voice you just extracted — eat your own dog food.

## What NOT to do
- Do NOT invent voice rules that aren't supported by the samples.
- Do NOT generalize from one sample. Two-sample minimum for any rule.
- Do NOT add filler like "your voice is unique and powerful" — say what's actually there.
- Do NOT recommend changes to the voice. The job is description, not prescription.
