# Memory types — when each one fits

Four types only. If a candidate doesn't fit one of these, it's not memory.

## user
**Fits:** durable facts about who the user is, what they know, how they work.
**Doesn't fit:** what they're working on right now (that's `project`), what they corrected you on (that's `feedback`).

Examples:
- "Senior Go engineer, new to React"
- "Solo founder, ships fast, allergic to corporate-speak"
- "Uses voice dictation — expect transcription quirks"

## feedback
**Fits:** rules for how you should work, derived from a correction OR a confirmation.
**Doesn't fit:** facts about the world or the project (those are `project` or `user`).

Lead with the rule. Always include `**Why:**` and `**How to apply:**`. Save corrections AND validated non-obvious choices — saving only corrections makes you drift cautious.

Examples:
- "No trailing summaries — the diff is enough" (correction)
- "Single bundled PR was right call for this refactor — don't split" (validated choice)
- "Tests must hit a real DB, not mocks" (correction with prior incident)

## project
**Fits:** active facts about ongoing work — deadlines, stakeholders, motivations behind decisions.
**Doesn't fit:** anything in code/docs/git (read those instead).

These decay fastest. Always include `**Why:**` so future-you can judge if the memory is still load-bearing. Convert relative dates to ISO ("Thursday" → "2026-05-07").

Examples:
- "Q2 launch on 2026-05-15 — public beta of Creative Diversity skill"
- "Auth rewrite is compliance-driven, not tech-debt — favor compliance over ergonomics in scope decisions"
- "Merge freeze begins 2026-03-05 for mobile release"

## reference
**Fits:** pointers to where info lives in external systems.
**Doesn't fit:** the info itself (just where to find it).

Examples:
- "Pipeline bugs tracked in Linear project INGEST"
- "Editorial calendar = Notion DB 'Editorial Calendar'"
- "Oncall latency dashboard: grafana.internal/d/api-latency"
