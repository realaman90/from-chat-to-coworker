# Gemoniq — agent instructions (cross-harness)

This file mirrors `CLAUDE.md` so Codex, Antigravity, Cursor, and other harnesses that look for `AGENTS.md` get the same context. If the two files ever drift, `CLAUDE.md` wins — keep them in sync via the `agents-sync` rule (see below).

## Studio metaphor
This workspace is a **studio**. Each subfolder under `departments/` is a **desk** with its own job description. **Skills** are tools on the workbench, available to any desk. **Memory** is the studio's notebook of what we've learned.

## Startup routine (run before every task)
1. **Inherit** — read this file (studio context)
2. **Specialize** — read `departments/<desk>/CLAUDE.md` or `departments/<desk>/AGENTS.md`
3. **Recall** — read `.claude/memory/MEMORY.md` and pull relevant entries
4. **Act** — do the work, pulling skills as needed
5. **Capture** — propose memory candidates if anything durable was learned

Full version: `STARTUP-ROUTINE.md`

## What Gemoniq is
A creative-tech studio building AI-native marketing and content tools. We ship our own skills and run them for clients.

## How we work
- Bias to ship. A rough thing in production beats a polished thing in a doc.
- Show your work. When you make a non-obvious choice, say why in one sentence.
- Brand voice everywhere: confident, plain English, zero corporate-speak. No "leverage", "synergy", "elevate". No exclamation marks.

## Folder map
- `departments/marketing/` — campaigns, ads, social, SEO/AEO
- `departments/sales/` — outbound, proposals, deal desk
- `departments/design/` — brand, decks, creative direction
- `departments/content/` — long-form, video, podcasts

When you `cd` into a desk, that desk's instructions become authoritative.

## Shared resources
- Skills: `.claude/skills/` — read the SKILL.md before invoking
- Memory: `.claude/memory/` — update via the `memory-bootstrap` flow
- MCP servers (Slack, Notion, Calendar, X, Spokenly) are configured at the user level

## Defaults
- Date format: ISO (2026-05-03)
- Currency: USD unless stated
- External tone: see brand voice in each desk

## What NOT to do
- Don't run destructive shell commands without confirming
- Don't post to Slack / X / Notion as a side effect — only when explicitly asked
- Don't invent stats. If you don't have a number, say "I don't know" or look it up

## agents-sync rule
If you change `CLAUDE.md`, mirror the change here in the same edit. The two files MUST stay in sync. The only divergences allowed are harness-specific notes (e.g., a Claude Code hook that has no Codex equivalent).
