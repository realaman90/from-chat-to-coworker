# Episode 1 — Running Order

**Working title:** *From Chat to Coworker — How to Actually Set Up an AI Agent*

**Target length:** ~45 min
**Audience:** Founders, marketers, ops people who've used ChatGPT but never set up a real agent. Some technical comfort.
**One-line promise:** By the end you'll know the difference between a chat, an agent, and an agent harness — and you'll see a working multi-desk AI studio you can copy tonight.

**Big metaphor:** *Studios, desks, tools, notebook.* A workspace is a studio. Each department is a desk in the studio. Skills are tools on the shared workbench. Memory is the studio's notebook of what we've learned. Five-step briefing — *Inherit. Specialize. Recall. Act. Capture.* — runs before every task.

---

## 0:00 — Cold open (60s)
- Show the final demo on screen for 10 seconds: cd into the project, run Claude Code, type `/marketing draft a launch announcement for our new film skill`, watch it pull persona + brand voice + tools and produce on-brand output.
- Cut to host: *"In the next 45 minutes I'll show you exactly how that folder is wired — and you can copy the structure tonight."*

## 2:00 — The 3 words people confuse (5 min)
Whiteboard segment. No screen.
- **Chat** — turn-by-turn, no tools, no memory beyond the window. ChatGPT.com circa 2023.
- **Agent** — a model + tools + a loop. It can decide to search, run code, write a file, then look at the result and decide again.
- **Agent harness** — the runtime that gives the agent its tools, files, permissions, hooks, and memory. Claude Code, Codex, Antigravity are harnesses.
- Analogy: model is the brain, harness is the body and the office.

## 7:00 — Quick tour: 3 harnesses, same task (8 min)
Same prompt — *"summarise the README and propose 3 improvements"* — into:
1. **Antigravity** (Google) — show the planner/executor split
2. **Codex** (OpenAI) — show the sandboxed execution
3. **Claude Code** (us) — show the file-tree awareness, hooks, skills

Don't pick a winner on screen. Say *"different defaults, same shape."*

## 15:00 — The big idea: a folder is a studio (3 min)
Pull up the Gemoniq demo folder.
```
gemoniq/                          # ← the studio
├── CLAUDE.md                     # studio-wide context (Claude harnesses)
├── AGENTS.md                     # same content for Codex / Antigravity / Cursor
├── STARTUP-ROUTINE.md            # the 5-step briefing
├── .claude/
│   ├── settings.json
│   ├── skills/                   # tools on the workbench (shared)
│   └── memory/                   # the studio's notebook
└── departments/                  # ← the desks
    ├── marketing/CLAUDE.md       # head-of-growth desk
    ├── sales/CLAUDE.md           # AE desk
    ├── design/CLAUDE.md          # design-lead desk
    └── content/CLAUDE.md         # head-of-content desk
```
Key line: *"Every CLAUDE.md is a job description. Every subfolder is a desk. Same studio, different desks."*

## 17:00 — The 5-step briefing (2 min)
Open `STARTUP-ROUTINE.md`. Read the five words off the page slowly: ***Inherit. Specialize. Recall. Act. Capture.*** Explain that the agent runs this on every task — it's the difference between an assistant and a coworker. Show one task running through all five.

## 19:00 — Walking through marketing — Gemoniq desk (4 min)
Open `gemoniq/departments/marketing/CLAUDE.md` line by line.
- Persona ("you are the head of growth at Gemoniq")
- Brand voice rules (do/don't list with concrete examples from `brand-voice.md`)
- Allowed tools in priority order
- Output format defaults
- Then `cd gemoniq/departments/marketing` and run a real task. Show the agent picking up the context automatically.

## 23:00 — Same shape, different soul (3 min)
**The payoff moment.** `cd ../../../client-acme/departments/marketing` and open *its* CLAUDE.md.
- Identical structure: persona / voice / tools / outputs / escalation
- Completely different content: ACME is a Boston RIA, every draft routes through compliance, no exclamation marks, no urgency, formal disclaimers required.
- Run the *same task* in both desks back-to-back. Show how the output transforms.
- Land the punch line: *"The folder is the org. The folder is the personality. Same skeleton, different soul."*

## 26:00 — Skills: prebuilt capabilities (5 min)
Quick demo, ~60s each. Don't try to demo all of them — pick 3 live, mention the others.

**Production skills (the work-horses):**
- **huashu-design** — generate a slide deck from a brief
- **image-gen** — text-to-image via Gemini
- **elevenlabs-audio** — voiceovers + music
- **gemoniq-seo** — keyword + SERP research
- **creative-diversity** — diversify ad sets

Show `.claude/skills/<name>/SKILL.md`. Make the point: skills are just folders with a SKILL.md and supporting files.

## 30:00 — Meta skills: build your own org in one prompt (4 min)
Three skills built specifically for viewers replicating this setup.
- **org-scaffold** — *"scaffold an AI org for a 4-person photography studio in Berlin"* → it asks 2 questions, then writes the whole folder tree with real CLAUDE.md content. Show this live in an empty folder.
- **brand-voice-extractor** — paste 3–5 of your existing posts/emails, get a do/don't list with examples. The thing that takes 30 minutes to write by hand.
- **memory-bootstrap** — at end of session, *"save what you learned"* — it proposes 5 memory candidates with sources. User approves selectively.

Punch line: *"You can write your own skill in 10 minutes. Or use these to write the rest of your skills."*

## 34:00 — MCP & native plugins (4 min)
- MCP = how the agent talks to outside systems (Slack, Notion, Calendar, X, Spokenly).
- Show 2 MCP calls live: post a draft to Slack, check tomorrow's calendar.
- Native plugins vs MCP — when to use which (one sentence each).

## 38:00 — Memory & self-learning (4 min)
- Open `.claude/memory/`. Show the 4 file types: user, feedback, project, reference.
- Walk through one real entry: *"user prefers terse responses, no trailing summaries"* — explain how it persists across sessions.
- Live demo: invoke `memory-bootstrap` on the current podcast session itself — meta moment.

## 42:00 — What to build first this week (2 min)
A 5-line take-home:
1. Pick one department you're already running (yours).
2. Write a CLAUDE.md for it (persona + 5 rules + 3 allowed tools).
3. Add one skill you'd reuse weekly.
4. Connect one MCP server (Slack or Notion).
5. Run it for a week. Add memory as it learns you.

## 44:00 — Outro (1 min)
- Repo link with this exact folder structure.
- Next episode tease: building your own skill from scratch.

---

## Demo cues (what I need open in tabs)
- Gemoniq demo folder in VS Code with file tree visible
- Three terminals (Antigravity, Codex, Claude Code) pre-warmed
- Slack workspace logged in (test channel)
- Notion test page
- Browser tab on a fresh empty folder for the "build it live" segment

## Risks / things that can go wrong on stream
- MCP auth tokens expiring mid-show — verify every MCP 30 min before record.
- Skill installs needing network — pre-cache.
- The image-gen / film-maker skills can take 30+ seconds — have a pre-rendered fallback ready.
