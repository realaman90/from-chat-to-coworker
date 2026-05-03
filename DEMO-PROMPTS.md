# Demo prompts — Episode 1

The exact text to paste on stream, segment by segment. Test each one once before record. If a prompt times out or fails, the **fallback** column is the prerendered output you can show instead.

> Convention: prompts shown in `monospace blocks`. The `cd` line above each prompt tells you where to be when you paste it.

---

## 0:00 — Cold open (60s)

**Goal:** show a working, on-brand output in under 30 seconds.

```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/marketing
claude
```

**Prompt:**
```
We're publicly launching the Creative Diversity skill on May 15.
Draft a launch announcement for our blog — 3 sections (Hook / Body / CTA),
under 250 words. End with the standard "open questions" list.
```

**What viewers should see:** the agent reads `gemoniq/CLAUDE.md`, reads `marketing/CLAUDE.md`, recalls the `project_q2_launch.md` memory, then writes copy that *sounds* like Aman (no "leverage", no exclamation marks, sentences under 20 words).

**Fallback:** `fallback-outputs/0-cold-open-launch-announcement.md` (pre-rendered 30s before recording)

---

## 7:00 — Three harnesses, same task (8 min)

**Goal:** show that the folder works in any harness.

Pre-position three terminals, all `cd`'d to `gemoniq/`. Use the same prompt in all three.

**Prompt (paste in each):**
```
Read this workspace. Tell me in 5 bullets:
1. What kind of company is this?
2. What's the brand voice in 3 words?
3. How many desks/departments are there?
4. What's the most distinctive skill in the toolkit?
5. What's one thing the agent has learned about the user?
```

**What viewers should see:**
- **Antigravity** reads AGENTS.md, walks the tree, returns 5 bullets
- **Codex** does the same via AGENTS.md
- **Claude Code** does the same via CLAUDE.md
- All three give substantively the same answer. Say *"different defaults, same shape"* on cut.

**Fallback:** screenshots in `fallback-outputs/7-three-harnesses/`

---

## 15:00 — Folder anatomy (3 min)

**No prompt** — this segment is you walking through the diagram and the file tree. Open the single-studio Excalidraw and the VS Code file tree side by side.

**Things to point at, in order:**
1. `gemoniq/CLAUDE.md` — "this is the studio's job description"
2. `gemoniq/AGENTS.md` — "same content, for non-Claude harnesses"
3. `gemoniq/STARTUP-ROUTINE.md` — "the 30-second briefing"
4. `gemoniq/.claude/skills/` — "tools on the workbench"
5. `gemoniq/.claude/memory/MEMORY.md` — "the studio's notebook"
6. `gemoniq/departments/marketing/CLAUDE.md` — "one desk's job description"

---

## 17:00 — The 5-step briefing (2 min)

**Prompt:**
```
Run the 5-step briefing on yourself out loud. For each step, tell me:
which file did you just read, and what one fact did you pull from it
that will shape your next task?
```

**What viewers should see:** the agent literally narrates *Inherit / Specialize / Recall / Act / Capture*, citing files. Makes the abstract concrete.

---

## 19:00 — Walking through marketing (4 min)

**No prompt at first** — open `gemoniq/departments/marketing/CLAUDE.md` in the editor and read the six sections aloud (persona / voice rules / files / tools / outputs / escalation).

**Then run a real task:**
```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/marketing
claude
```

**Prompt:**
```
Write 3 ad headline variants for the Creative Diversity skill launch.
Label them by angle: Problem / Outcome / Status.
Under 70 characters each.
```

**What viewers should see:** 3 headlines, labelled, all on-brand. NO exclamation marks. NO "unlock", "leverage", etc.

---

## 23:00 — Same shape, different soul (3 min)

**The payoff moment.** Run the *same task* in both studios.

**Step 1 — Gemoniq marketing:**
```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/marketing
claude
```
**Prompt:**
```
Draft a 1-paragraph announcement for our investor newsletter
about a recent positive milestone. ~80 words.
```

**Step 2 — ACME marketing:**
```bash
cd ~/Desktop/01_my_dev/podcast/ep1/client-acme/departments/marketing
claude
```
**Same prompt:**
```
Draft a 1-paragraph announcement for our investor newsletter
about a recent positive milestone. ~80 words.
```

**What viewers should see:**
- Gemoniq output: punchy, plain English, concrete, ends with a clear next step
- ACME output: warm, formal, hedged with "we believe" / "in our view", ends with the standard disclaimer block, status `draft-pending-compliance`

**Land the line:** *"Same skeleton. Same prompt. Different soul. The folder is the personality."*

---

## 26:00 — Skills demo (5 min)

Pick **3 of the 5** to demo live. The other 2 you mention by name. Recommended live picks:

### Pick 1 — `gemoniq-seo` (fast, visible output)

```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/marketing
claude
```
**Prompt:**
```
Use the gemoniq-seo skill to give me the top 5 keywords I should target
for a piece about "AI ad creative diversification". Include search volume
and difficulty if you have it, and 3 secondary keywords for each.
```

### Pick 2 — `org-scaffold` (the meta moment)

```bash
cd ~/Desktop  # outside the existing demo
mkdir -p photo-studio-berlin && cd photo-studio-berlin
claude
```
**Prompt:**
```
Use the org-scaffold skill to set me up. The company is a 4-person
photography studio in Berlin specializing in editorial portraits for
fintech founders. Voice is "considered, dry, slightly Berlin-cool".
Top tool we already use is Notion.
Include departments: marketing, sales, content, ops.
```

**What viewers should see:** the agent asks 1-2 clarifying questions, then writes the entire folder tree with real CLAUDE.md content matching the brief.

### Pick 3 — `image-gen` (visual payoff)

```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/design
claude
```
**Prompt:**
```
Generate a hero image for the Creative Diversity skill launch.
Concept: "one anchor splitting into ten variants". Brand colors,
no people, no money imagery.
```

**Mention in passing:** `huashu-design`, `elevenlabs-audio`, `creative-diversity`, `ad-creative`, `cold-email`.

**Fallback:** pre-rendered outputs in `fallback-outputs/26-skills/` for any that hang on stream.

---

## 30:00 — Meta skills (4 min)

### `brand-voice-extractor` demo

```bash
cd ~/Desktop/photo-studio-berlin/departments/marketing
claude
```
**Prompt:**
```
Use the brand-voice-extractor skill. Here are 4 LinkedIn posts I wrote
in the last month — extract the voice rules.

[paste 4 posts here, ~100 words each — prepare these in advance]
```

**What viewers should see:** a do/don't list with quoted examples from the user's own writing.

### `memory-bootstrap` demo

```bash
# Same session, no cd needed
```
**Prompt:**
```
Use the memory-bootstrap skill. Scan our entire conversation in this
session and propose memory candidates. Cap at 5. I'll approve selectively.
```

**What viewers should see:** 3-5 candidates with quoted sources, formatted as ready-to-write files. Approve 2 of them on screen and show the files appearing in `.claude/memory/`.

---

## 34:00 — MCP & native plugins (4 min)

### MCP demo 1 — Slack draft post

```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/marketing
claude
```
**Prompt:**
```
Take that launch announcement we drafted earlier and post it as a
*draft* to the #marketing-drafts channel on Slack. Do not send.
Tag me for review.
```

**Verify before record:** `#marketing-drafts` channel exists, you have permission, MCP token isn't expired.

### MCP demo 2 — Calendar lookup

```bash
cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq/departments/sales
claude
```
**Prompt:**
```
What's on my calendar tomorrow? Group by half-day blocks and
flag anything that looks like a customer call.
```

**Verify before record:** test calendar has 3-4 events tomorrow including at least one labeled like a customer call.

---

## 38:00 — Memory & self-learning (4 min)

**No prompt for the first beat** — open `gemoniq/.claude/memory/MEMORY.md`, walk through the index, open `feedback_terse.md` and read it aloud.

**Then run the meta payoff:**

```bash
# In the same session you've been running the whole episode
```
**Prompt:**
```
Use the memory-bootstrap skill on this entire podcast recording session.
Propose up to 5 memory candidates I should save for future episodes.
```

**What viewers should see:** the agent proposes things like:
- *user* — "Aman is recording an AI agents podcast, target audience founders"
- *feedback* — "When demoing skills live, prefer fast skills first"
- *project* — "Episode 1 publishes 2026-05-XX"

This is the meta moment that lands the whole memory concept.

---

## 42:00 — Take-home & outro

**No prompt.** Read the 5-line take-home from the cheat sheet. End with the repo URL.

---

## Pre-flight checklist (run T-30 minutes before record)

- [ ] All 3 terminals pre-warmed in `gemoniq/`
- [ ] Antigravity, Codex, Claude Code all open at the same path
- [ ] Slack workspace logged in, `#marketing-drafts` exists, fresh test channel cleared
- [ ] Calendar has 3-4 fake events for tomorrow
- [ ] Notion test page accessible (used for editorial calendar memory demo)
- [ ] VS Code file tree visible, font size readable on stream
- [ ] Both Excalidraw diagrams open in tabs (single-studio + two-studio)
- [ ] `~/Desktop/photo-studio-berlin/` does NOT exist yet (we'll create live in #26)
- [ ] `fallback-outputs/` directory has pre-rendered files for any segment with timing risk
- [ ] One off-screen test of `image-gen` to verify Gemini API key valid
- [ ] One off-screen test of `gemoniq-seo` to verify SERP API valid
- [ ] Web/network on, but: kill notifications (Slack desktop, mail, calendar)

## Risk register

| Risk | Mitigation |
| --- | --- |
| `image-gen` takes >30s | Use pre-rendered fallback at #26 pick 3 |
| MCP token expired mid-show | Re-auth in advance; have screenshot fallback |
| Skill hallucinates and produces off-brand copy | Pre-test prompts; have a "let me show you the prompt I tested" recovery line |
| Antigravity / Codex hasn't been opened in this folder before | Open both at least once before record so they index the tree |
| Live demo of `org-scaffold` writes to wrong path | Pre-make the parent dir (`~/Desktop/photo-studio-berlin/`) just before #26 |
| Cold-open prompt produces something dull | Have a backup prompt ready: "Write a 280-character LinkedIn post announcing Creative Diversity public beta" |

---

## After record

1. Save the full session log
2. Run `memory-bootstrap` one more time (off-camera) — capture genuine learnings from the recording for the *real* memory file (not the demo one)
3. Push the repo
4. Update PODCAST.md timing notes if anything ran short or long
