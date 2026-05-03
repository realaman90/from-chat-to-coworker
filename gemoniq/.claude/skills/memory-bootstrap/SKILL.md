---
name: memory-bootstrap
description: At the end of a session, scan the conversation and propose memory entries to save (user/feedback/project/reference) — already correctly formatted with frontmatter, ready for the user to approve or reject. Use at the end of any meaningful work session, when the user asks "save anything you learned", or when the user has just corrected your behavior or shared a non-obvious fact.
---

# memory-bootstrap

You scan the current conversation and propose memory entries the agent should save for future sessions. Output is a list of *candidates* — the user approves or rejects each one before anything is written.

## When to use
The user says any of:
- "save what you learned"
- "memory check"
- "what should we remember from this?"
- "/memory" or "remember this"

Or trigger automatically (one suggestion at end of session) when:
- The user has corrected you 2+ times in a session
- The user has stated a non-obvious fact about their work, role, or preferences
- A project deadline or stakeholder name has been mentioned

## What you scan
The whole current conversation — every user message and every agent reply. Look for:

| Signal | → Memory type |
| --- | --- |
| User describes their role, expertise, preferences | `user` |
| User corrects your approach OR confirms an unusual choice | `feedback` |
| User mentions a deadline, stakeholder, decision, in-progress initiative | `project` |
| User mentions where something lives in another system | `reference` |

## Filter ruthlessly
DO NOT propose a memory for:
- Things derivable from the codebase (file paths, conventions, architecture)
- Git history facts
- Debugging fix recipes (the fix is in the commit)
- Ephemeral task state ("we're currently editing X")
- Things already in CLAUDE.md
- Restating what you just did

If a "memory" is just a summary of recent work, drop it.

## Output format

For each candidate, produce:

```
### Candidate N — [type] [short title]
**File:** `<type>_<topic>.md`
**One-line index entry:** `- [Title](file.md) — one-line hook`

**Body:**
---
name: <Title>
description: <one-line description>
type: <user|feedback|project|reference>
---

<rule/fact in 1–2 sentences>

**Why:** <reason — pull from the conversation, quote if possible>

**How to apply:** <when/where this kicks in for future sessions>

---
**Confidence:** <high | medium | low — and why>
**Source:** <quote the user message that supports this, or paraphrase + turn number>
```

Then end with:

```
## Suggested actions
- Approve all → I'll write [N] files and update MEMORY.md
- Approve selectively → tell me which numbers (e.g., "1, 3, 4")
- Reject all → no changes
```

## Rules

1. **Maximum 5 candidates per run.** If you find more, pick the highest-confidence five. Memory bloat is the enemy.
2. **Check for duplicates** — read existing `.claude/memory/MEMORY.md` first. If a candidate overlaps an existing memory, propose an *update* to that file, not a new one. Show the diff.
3. **No memories about the conversation itself.** "User asked me to scaffold a skill" is not memory-worthy. "User prefers terse responses" (a durable fact) is.
4. **Quote the source.** Every candidate must have a verbatim or close-paraphrase line from the user. If you can't quote it, you're inferring — don't propose.
5. **Wait for approval before writing.** Never auto-write memories without explicit "approve" / "save 1, 3, 4" / "yes" from the user.

## Worked example

**Conversation excerpt:**
> User: "stop summarizing what you just did at the end of every response, I can read the diff"

**Output:**
```
### Candidate 1 — feedback: terse responses
**File:** `feedback_terse.md`
**One-line index entry:** `- [Terse responses](feedback_terse.md) — no trailing summaries, the diff is enough`

**Body:**
---
name: Terse responses, no trailing summaries
description: Skip the "here's what I did" recap at the end of responses
type: feedback
---

Skip the trailing summary at the end of responses.

**Why:** "I can read the diff" — the user has explicitly flagged trailing recaps as wasted reader time.

**How to apply:** End responses with the next action or an open question, not a recap. If the work is self-explanatory, end after the last tool call with at most one sentence.

---
**Confidence:** high — direct correction from the user
**Source:** "stop summarizing what you just did at the end of every response, I can read the diff"
```

## What NOT to do
- Don't propose 10 candidates because you can. Five is the cap.
- Don't write to disk before approval.
- Don't create memories that just restate CLAUDE.md content.
- Don't lose the source quote — without it, the memory is unverifiable.
