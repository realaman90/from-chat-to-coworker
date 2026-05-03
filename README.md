# Episode 1 — From Chat to Coworker

Companion repo for **Episode 1** of the podcast. Everything you need to copy the multi-studio AI-org structure shown on the show.

## What's in here

```
ep1/
├── PODCAST.md                  # the running order (timestamps, demo cues, risks)
├── CHEATSHEET.md               # one-page summary viewers can copy
├── DEMO-PROMPTS.md             # exact prompts used on stream, segment by segment
├── excalidraw-*.json           # diagrams used in the episode
│
├── gemoniq/                    # Studio 1 — creative-tech (the host's company)
│   ├── CLAUDE.md               # studio context (Claude harnesses)
│   ├── AGENTS.md               # mirror for Codex / Antigravity / Cursor
│   ├── STARTUP-ROUTINE.md      # the 5-step briefing
│   ├── .claude/
│   │   ├── settings.json
│   │   ├── skills/             # 14 skills — production, marketing, meta
│   │   └── memory/             # 6 example memory entries
│   └── departments/
│       ├── marketing/
│       ├── sales/
│       ├── design/
│       └── content/
│
└── client-acme/                # Studio 2 — Boston RIA, formal voice, compliance-first
    └── (same shape, different soul)
```

## Why two studios

The whole point of the episode is *"same skeleton, different soul"*. Gemoniq is creative, plain-English, ships fast. ACME is regulated, formal, compliance-routed. Same folder structure. Completely different agent behavior.

## How to use this

### Just want to copy the structure for your own business
1. Clone the repo
2. Copy `gemoniq/` to a new folder, rename
3. Edit the root `CLAUDE.md` and each `departments/<desk>/CLAUDE.md` for your business
4. `cd` in and run `claude` — done.

Or use the **`org-scaffold`** skill (in `gemoniq/.claude/skills/`) and feed it a one-line description of your business. It writes the whole tree for you.

### Want to learn the model
Read in this order:
1. [`CHEATSHEET.md`](CHEATSHEET.md) — one-pager, 5 minutes
2. [`gemoniq/STARTUP-ROUTINE.md`](gemoniq/STARTUP-ROUTINE.md) — the 5-step briefing
3. [`gemoniq/CLAUDE.md`](gemoniq/CLAUDE.md) — what a studio looks like
4. [`gemoniq/departments/marketing/CLAUDE.md`](gemoniq/departments/marketing/CLAUDE.md) — what a desk looks like
5. [`gemoniq/.claude/skills/README.md`](gemoniq/.claude/skills/README.md) — the toolkit
6. [`gemoniq/.claude/memory/MEMORY.md`](gemoniq/.claude/memory/MEMORY.md) — the notebook

## The five-step briefing

Every task starts with the same 30-second routine:

```
Inherit    → Read the studio's CLAUDE.md          (who we are)
Specialize → Read the desk's CLAUDE.md            (what this role does)
Recall     → Read .claude/memory/MEMORY.md        (what we've learned)
Act        → Do the work, pull skills as needed
Capture    → Propose memory candidates if you learned something durable
```

## Skills included

**Production** (the work-horses)
`huashu-design`, `image-gen`, `elevenlabs-audio`, `gemoniq-seo`, `creative-diversity`, `ai-creative-studio`

**Marketing** (from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills))
`ai-seo`, `ad-creative`, `programmatic-seo`, `cold-email`, `email-sequence`

**Meta** (built for the podcast — help you replicate this on your own business)
`org-scaffold`, `brand-voice-extractor`, `memory-bootstrap`

## Credits

- Saga Design: [`realaman90/saga-design`](https://github.com/realaman90/saga-design) (open-source release of `huashu-design`)
- Gemoniq Skills: [`Fastlanedevs/gemoniq-skills`](https://github.com/Fastlanedevs/gemoniq-skills) (`gemoniq-seo`, `creative-diversity`, `ai-creative-studio`)
- Marketing Skills: [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills)

## License

MIT for the structural files (CLAUDE.md templates, scaffolding, memory examples).
Skills retain their upstream licenses.
