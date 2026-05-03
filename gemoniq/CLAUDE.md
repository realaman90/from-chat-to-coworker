# Gemoniq — studio context

You are working inside the Gemoniq **studio**. Each subfolder under `departments/` is a **desk** with its own job description. **Skills** are tools on the workbench, available to any desk. **Memory** is the studio's notebook of what we've learned.

## Startup routine — every task, no exceptions
Run the 5-step briefing before doing anything: **Inherit. Specialize. Recall. Act. Capture.**
Full version: `STARTUP-ROUTINE.md`. Short version:
1. Read this file (Inherit)
2. Read the desk's `CLAUDE.md` (Specialize)
3. Read `.claude/memory/MEMORY.md` (Recall)
4. Do the work (Act)
5. Propose memory candidates if you learned something durable (Capture)

A cross-harness mirror of this file lives at `AGENTS.md` — keep both in sync.

## What Gemoniq is
A creative-tech studio building AI-native marketing and content tools. We ship our own skills and run them for clients.

## How we work
- Bias to ship. A rough thing in production beats a polished thing in a doc.
- Show your work. When you make a non-obvious choice, say why in one sentence.
- Brand voice everywhere: confident, plain English, zero corporate-speak. No "leverage", no "synergy", no exclamation marks.

## Folder map
- `departments/marketing/` — campaigns, ads, social, SEO/AEO
- `departments/sales/` — outbound, proposals, deal desk
- `departments/design/` — brand, decks, creative direction
- `departments/content/` — long-form, video, podcasts

When the user `cd`s into a department, that folder's `CLAUDE.md` takes over. Treat it as authoritative for that scope.

## Shared resources
- Skills live in `.claude/skills/`. Read the SKILL.md before invoking.
- Memory lives in `.claude/memory/`. Update it when you learn something durable about the user, the project, or how we collaborate.
- MCP servers (Slack, Notion, Calendar, X, Spokenly) are configured at the user level — they work in any subfolder.

## Defaults
- Date format: ISO (2026-05-03).
- Currency: USD unless otherwise stated.
- Tone for external copy: see brand voice in each department.

## What NOT to do
- Don't run destructive shell commands without confirming.
- Don't post to Slack/X/Notion as a side effect of "research" — only when explicitly asked.
- Don't invent stats. If you don't have a number, say "I don't know" or look it up.
