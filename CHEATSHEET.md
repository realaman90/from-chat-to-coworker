# Episode 1 — Cheat sheet

The one page you can copy. Steal the structure, rename for your business.

## The mental model

| Term | What it is | Example |
| --- | --- | --- |
| **Chat** | Model + window. No tools, no memory beyond the convo. | ChatGPT.com |
| **Agent** | Model + tools + a loop that decides what to do next. | A model that can search, write a file, then re-plan. |
| **Harness** | The runtime that gives the agent its tools, files, permissions, and memory. | Claude Code, Codex, Antigravity |

## Folder anatomy (copy this)

```
your-company/
├── CLAUDE.md                          # company-wide context — voice, principles, escalation
├── .claude/
│   ├── settings.json                  # permissions, hooks
│   ├── skills/                        # reusable capabilities (one folder each)
│   │   └── <skill-name>/SKILL.md
│   └── memory/                        # what the agent learned about you
│       ├── MEMORY.md                  # index — one line per memory
│       └── <type>_<topic>.md          # individual entries
└── departments/
    ├── marketing/CLAUDE.md            # persona + brand voice + tools
    ├── sales/CLAUDE.md
    ├── design/CLAUDE.md
    └── content/CLAUDE.md
```

## What goes in a department CLAUDE.md

1. **Persona** — who they are, who they report to, what they own
2. **Voice rules** — do list, don't list, with concrete examples
3. **Allowed tools** — in priority order (skills, MCPs, web)
4. **Output defaults** — format, structure, what to always include
5. **What NOT to do** — guardrails, especially for anything destructive or external
6. **When to escalate** — the boundary between "ship it" and "ask the human"

## Memory types (4 only)

| Type | Save when... | Example |
| --- | --- | --- |
| `user` | You learn about the person — role, goals, knowledge | "Solo founder, ships fast, allergic to corporate-speak" |
| `feedback` | They correct you OR confirm a non-obvious choice | "No trailing summaries — the diff is enough" |
| `project` | You learn an active fact about ongoing work | "Public beta launches 2026-05-15" |
| `reference` | You learn where info lives in another system | "Editorial calendar = Notion DB 'Editorial Calendar'" |

## Skills — when to build one

Build a skill when you do the same thing more than 3 times AND the prompt is non-trivial. A skill is just:
- A folder
- A `SKILL.md` with a `name`, `description`, and instructions
- Optional `scripts/`, `references/`, `assets/`

## MCP — what to plug in first

Pick the system you already check 5x a day. Most useful for most people, in order:
1. **Notion** or **Google Drive** — where docs live
2. **Slack** — where decisions happen
3. **Calendar** — where time is
4. **Your CRM / ticketing** — where work is tracked

## Build it tonight (15 min)

1. `mkdir my-company && cd my-company`
2. `mkdir -p .claude/skills .claude/memory departments/<your-team>`
3. Write a 20-line CLAUDE.md at the root (voice + escalation)
4. Write a 30-line CLAUDE.md in your department (persona + tools + output format)
5. Run `claude` from the root. Ask it to do one task you actually need to do today.
6. When it gets something subtly wrong, save the correction as a `feedback` memory.

That's it. The "AI org" is just folders, files, and a few good instructions.
