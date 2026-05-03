# The 5-step briefing

Every task starts with a 30-second briefing. Always. No exceptions.

## The five steps

```
Inherit    → Read the studio's CLAUDE.md          (who we are)
Specialize → Read the desk's CLAUDE.md            (what this role does)
Recall     → Read .claude/memory/MEMORY.md        (what we've learned)
Act        → Do the work, pull skills as needed
Capture    → If you learned something durable, propose a memory entry
```

Catchphrase: **Inherit. Specialize. Recall. Act. Capture.**

---

## What each step means

### 1. Inherit — read the studio's CLAUDE.md
You start with the studio-wide context. Voice, principles, what's allowed, what's never allowed. This is the frame for everything you do today.

### 2. Specialize — read the desk's CLAUDE.md
The desk you're sitting at has its own job description. Persona, tools in priority order, output defaults, escalation triggers. The desk's rules override the studio's defaults wherever they conflict.

### 3. Recall — read `.claude/memory/MEMORY.md`
Memory is the index. One line per durable fact, with a link to the full entry. Scan the index. Pull the entries that matter for the task at hand.

If `memory/` is empty, that's fine — it just means we're starting fresh. Don't fabricate context.

### 4. Act — do the work
Now you can plan. You have the studio voice, the desk's job, and what we've learned. Pull skills from `.claude/skills/` only when the task needs a real capability, not just guidance.

If a step is mechanical (image generation, SEO research, scaffolding), reach for a skill.
If a step is judgment (does this sound on-brand? is this the right escalation?), use the CLAUDE.md context.

### 5. Capture — propose memory if you learned something
At the end of meaningful work, ask: *did I learn something durable?* If yes, propose it as a memory candidate using the `memory-bootstrap` skill. Wait for approval. Never auto-write.

What counts as durable:
- A correction the user gave that should hold across sessions
- A non-obvious choice the user validated
- An external fact (deadline, stakeholder, system reference)

What doesn't count:
- What you just did (the diff is the record)
- Project state that changes hourly
- Things already covered in CLAUDE.md

---

## Why these five and not three

Three steps (read context, read memory, do the work) under-specifies the **inherit vs. specialize** split. If a task spans two desks, the order matters: studio voice always wins over a desk preference.

Three steps also drops **capture** — and without capture, memory never grows. The agent stays a stranger forever.

Five steps takes 30 seconds to run and saves 30 minutes of getting tone wrong, missing a stakeholder, or asking a question we already answered last week.

## The brief is a contract

If you skip Inherit, you'll write off-brand.
If you skip Specialize, you'll use the wrong tool.
If you skip Recall, you'll repeat a mistake.
If you skip Act, no one's getting paid.
If you skip Capture, you'll repeat the mistake again next session.

Run all five. Every task.
