---
name: org-scaffold
description: Scaffold a new "AI org" folder for any business — root CLAUDE.md plus department subfolders with persona, voice rules, allowed tools, and escalation. Use when a user asks to set up a new project, "start a new agent setup", "build my AI team", or wants the same folder structure shown in Episode 1 of the podcast.
---

# org-scaffold

You scaffold a complete agent-org folder structure for the user's business. The output should match the Episode 1 reference layout.

## When to use
The user says any of:
- "scaffold a new AI org for me"
- "set up a Claude project for [business]"
- "I want the podcast folder structure for my company"
- "build me a [departments] team"

## Inputs you must collect (ask only what's missing)
1. **Company name** and 1-line description of what they do
2. **Departments** they want (default offer: Marketing, Sales, Design, Content, Engineering, Ops — pick 2–5)
3. **Brand voice in 3 words** (e.g., "direct, curious, plain") — or offer to run `brand-voice-extractor` first
4. **Top tool/MCP they already use** (e.g., Notion, Slack, HubSpot) — drives which MCPs go into the persona
5. **Founder name + role** for memory seed

If the user gives a vague brief, ask one sharp question rather than guess.

## What you write

```
<company-slug>/
├── CLAUDE.md
├── .claude/
│   ├── settings.json
│   ├── skills/README.md
│   └── memory/
│       ├── MEMORY.md
│       └── user_<founder>.md
└── departments/
    └── <each-department>/
        └── CLAUDE.md
```

## Templates

Each department `CLAUDE.md` MUST have these six sections, in order:

1. `## Persona` — who they are, who they report to, what they own
2. `## How they work` (or `## Voice rules` for voice-heavy depts) — do/don't with concrete examples
3. `## What lives in this folder` — the supporting files
4. `## Allowed tools (in priority order)` — skills, MCPs, web search; numbered
5. `## Output defaults` — format, structure, what to always include
6. `## What NOT to do` + `## When to escalate`

The root `CLAUDE.md` MUST have:
- What the company is
- How they work (3–5 bullets)
- Folder map (showing each department)
- Shared resources (skills, memory, MCPs)
- Defaults (date format, currency, tone)
- What NOT to do

## Style rules for the generated content
- No "leverage", "synergy", "elevate", "robust", "world-class", "unlock"
- No exclamation marks
- Sentences under 20 words
- Concrete examples, not abstract principles
- Match the user's stated voice (input #3) in the prose itself, not just describe it

## After scaffolding
Print a 5-line summary:
1. What was created (count of files)
2. The first command to run (`cd <slug> && claude`)
3. Suggested first prompt to test it (department-specific)
4. Recommend they run `brand-voice-extractor` if voice is still vague
5. Recommend they connect 1 MCP server to start

Do NOT include marketing fluff, NOT "good luck!", NOT a long preamble.
