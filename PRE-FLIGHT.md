# Pre-flight checks — Episode 1

Run this list before record. Items are grouped by what fails the show vs. what just looks unpolished.

---

## Harness verification

### ✅ Claude Code — verified 2026-05-03
- Version: `2.1.123`
- Test: `claude --print "Read AGENTS.md and CLAUDE.md..."`  → returned correct studio identity, voice (3 words), 4 desks
- Conclusion: works out of the box, reads CLAUDE.md / AGENTS.md / departments.

### ⚠️ Codex — **NEEDS UPGRADE BEFORE RECORD**
- Currently installed: `codex-cli 0.91.0` (path: `/opt/homebrew/bin/codex`, npm install)
- Required: `0.128.0+` (current Homebrew cask)
- Symptom: every model request returns `400 Bad Request — 'gpt-5.4' model requires a newer version of Codex`
- Fix:
  ```bash
  npm install -g @openai/codex@latest
  # or
  brew install --cask codex
  ```
- After upgrade, run this verification:
  ```bash
  cd ~/Desktop/01_my_dev/podcast/ep1/gemoniq
  codex exec --skip-git-repo-check "Read AGENTS.md. In 3 bullets: workspace? voice in 3 words? the 4 desks?"
  ```
  Expected: same answer Claude Code gave (Gemoniq creative-tech studio, plain English, marketing/sales/design/content).

### 🔍 Antigravity — manual check required (GUI)
- Version: `1.107.0` ✓
- Binary launches ✓
- Antigravity is a VS Code-based IDE — cannot verify programmatically.
- **Manual steps before record:**
  1. `antigravity ~/Desktop/01_my_dev/podcast/ep1/gemoniq`
  2. Open the chat panel
  3. Type the same verification prompt: *"Read AGENTS.md. In 3 bullets: workspace? voice in 3 words? the 4 desks?"*
  4. Confirm it returns the right answer
  5. Close Antigravity, leave it warm in the dock for the show

---

## Demo tab / terminal layout (T-30 min before record)

- [ ] **Terminal 1** — Claude Code, `cd gemoniq/`, ready
- [ ] **Terminal 2** — Codex (after upgrade), `cd gemoniq/`, ready
- [ ] **Terminal 3** — Antigravity GUI, project open at `gemoniq/`
- [ ] **Terminal 4** — empty, will `cd ~/Desktop/photo-studio-berlin` for the org-scaffold demo
- [ ] **VS Code** — file tree visible, font 16+, `gemoniq/` open
- [ ] **Browser tabs:**
  - Excalidraw single-studio diagram
  - Excalidraw two-studio diagram
  - GitHub repo: https://github.com/realaman90/from-chat-to-coworker
  - Slack `#marketing-drafts` channel
  - Calendar showing tomorrow

---

## API & MCP auth

- [ ] **Claude Code** — verified by passing harness test above
- [ ] **Codex** — verify after upgrade
- [ ] **Anthropic API key** — set, valid, not rate-limited
- [ ] **Gemini API key** (image-gen, huashu-design) — verify with one off-screen image generation
- [ ] **ElevenLabs API key** (elevenlabs-audio) — verify with a 1-line voice generation
- [ ] **SERP API** for gemoniq-seo — verify off-screen run
- [ ] **MCP: Slack** — `#marketing-drafts` channel exists, MCP is logged in (`/mcp` in Claude Code shows ✓)
- [ ] **MCP: Notion** — auth fresh, "Editorial Calendar" DB readable
- [ ] **MCP: Google Calendar** — auth fresh, tomorrow has 3-4 test events
- [ ] **MCP: X / Twitter** — only used for read-only research; verify auth
- [ ] **MCP: Spokenly** — not needed for episode but useful if I want to demo voice input

---

## Network & environment

- [ ] Wired ethernet (don't depend on Wi-Fi)
- [ ] Slack desktop notifications: **disabled**
- [ ] Mail / Calendar pop-ups: **disabled**
- [ ] Do Not Disturb on
- [ ] iMessage notifications off
- [ ] Camera + mic verified once
- [ ] Disk has 5+ GB free (image-gen / film-maker outputs can be large)

---

## Workspace state

- [ ] `~/Desktop/photo-studio-berlin/` does NOT exist (we'll create it on stream during the org-scaffold demo)
- [ ] `gemoniq/.claude/activity.log` deleted or fresh — we'll show it filling up during the hooks segment
- [ ] No partially-edited files left from rehearsal — `git status` clean
- [ ] `client-acme/` has no draft files in `client-acme/**/drafts/` (deliberately empty for the demo)
- [ ] All Excalidraw diagrams render at the right zoom level on the actual recording screen

---

## Brand-voice samples for the brand-voice-extractor demo

You'll need ~4 short samples of your *own* writing to feed the skill on stream. Pre-pick these so you don't dig for them live:

- [ ] Sample 1 — a recent LinkedIn post (~80-100 words)
- [ ] Sample 2 — an essay opener you're proud of (first 3 paragraphs)
- [ ] Sample 3 — a product copy line
- [ ] Sample 4 — a tweet/X post

Save them to `~/Desktop/podcast-samples.md` so you can `cat` them mid-show.

---

## Final dry-run

- [ ] Run the cold-open prompt once, off-camera, in the gemoniq/marketing terminal — confirm the output is on-brand and under 30 seconds
- [ ] Run the same-task-both-studios prompts once each — confirm the contrast is *visible* (Gemoniq punchy, ACME hedged + disclaimer)
- [ ] Run `gemoniq-seo` once — confirm the API works and the output is presentable
- [ ] Run `image-gen` once — capture the output as fallback in case it's slow on stream

---

## Risk register (excerpt — full list in [DEMO-PROMPTS.md](DEMO-PROMPTS.md))

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Codex CLI not upgraded | high | Upgrade now, verify with the test prompt above |
| Antigravity not warm in dock | medium | Open it 10 min before record |
| MCP token expired mid-show | medium | Re-auth all MCPs T-30; have screenshot fallback |
| Image-gen takes >30s | medium | Pre-render the cold-open output, swap if slow |
| Cold-open prompt produces something dull | low | Test it three times, pick the best output as the "live" target |
| Skill hallucinates | low | Pre-test prompts; recovery line: *"and here's the version I tested earlier"* |

---

## Sign-off

I will record after every item above is checked. If something is unchecked, I either fix it or remove the segment that depends on it from the running order.

— Aman
