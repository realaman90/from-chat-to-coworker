---
name: Editorial calendar lives in Notion
description: Notion database for content scheduling — pull/write drafts here
type: reference
---

Editorial calendar is in Notion, in the "Content" team space, database titled "Editorial Calendar".

Schema:
- `Title` (title)
- `Status` (select: Idea, Drafting, Review, Scheduled, Published)
- `Channel` (select: Essay, Podcast, Video, Social Thread, Newsletter)
- `Publish Date` (date)
- `Owner` (person)
- `Draft Link` (url)

Use the Notion MCP to fetch upcoming items and write new drafts back. New ideas default to Status=Idea.
