# Skills in this workspace

A skill is a folder with a `SKILL.md` (instructions) plus optional supporting files (scripts, references, assets). The agent reads the SKILL.md when the skill is triggered and follows its instructions.

## What's installed

**Production skills** — the work-horses Gemoniq actually uses:

| Skill | What it does | Used by | Source |
| --- | --- | --- | --- |
| `huashu-design` | High-fidelity HTML decks, prototypes, slides, design variants | Design, Content, Marketing | Public: [realaman90/saga-design](https://github.com/realaman90/saga-design) |
| `image-gen` | Text-to-image and image editing via Gemini | Design, Marketing, Content | Built in-house |
| `elevenlabs-audio` | Voiceovers, music, sound effects via ElevenLabs | Content | Built in-house |
| `gemoniq-seo` | Keyword research, SERP analysis, AEO, content gap | Marketing, Content | Public: [Fastlanedevs/gemoniq-skills](https://github.com/Fastlanedevs/gemoniq-skills) |
| `creative-diversity` | Diversify ad sets — same product, different "why" | Marketing | Public: [Fastlanedevs/gemoniq-skills](https://github.com/Fastlanedevs/gemoniq-skills) |
| `ai-creative-studio` | On-brand image production pipeline using Nano Banana | Design, Marketing | Public: [Fastlanedevs/gemoniq-skills](https://github.com/Fastlanedevs/gemoniq-skills) |

**Marketing skills** — pulled from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills):

| Skill | What it does | Used by |
| --- | --- | --- |
| `ai-seo` | Optimize content for AI search engines and LLM citations (AEO) | Marketing, Content |
| `ad-creative` | Generate headlines, descriptions, full ad campaigns at scale | Marketing |
| `programmatic-seo` | Generate SEO-driven pages at scale using templates | Marketing |
| `cold-email` | B2B cold outreach emails and follow-up sequences | Sales |
| `email-sequence` | Drip campaigns and lifecycle email flows | Marketing |

**Meta skills** — built for the podcast, help viewers replicate this setup on their own business:

| Skill | What it does | When to invoke |
| --- | --- | --- |
| `org-scaffold` | Generate a full agent-org folder for any business — root + departments | "set up an AI org for me", "scaffold a Claude project" |
| `brand-voice-extractor` | Read 3–10 samples of the user's writing, output a do/don't list with examples | "extract my brand voice", before writing a department CLAUDE.md |
| `memory-bootstrap` | Scan the conversation, propose memory entries (user/feedback/project/reference) | End of session, "save what you learned", after a correction |

## How to add your own
1. `mkdir .claude/skills/<your-skill>`
2. Create `SKILL.md` with frontmatter: `name`, `description`, optional `allowed-tools`
3. Add any supporting scripts under `scripts/` and references under `references/`
4. The agent picks it up automatically next session.

See the existing SKILL.md files for working examples.
