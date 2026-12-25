---
name: yt-seo
description: "Write a YouTube video's description, the few tags worth having, and the three searches the video should show up for, checked against the title. Use for /yt-seo, \"write my description\", \"tags\", \"YouTube SEO\", \"help this video get found\", \"nobody is finding this video\"."
argument-hint: "[the video, its script or transcript]"
---

# /yt-seo

Search is a smaller lever than the title and thumbnail, and a bigger one than people think for
videos that stay useful for years. If the video is for the subscriber feed (news, a reaction, a
vlog), say so and spend the effort on `/yt-package` instead.

## Before you write

1. Read `~/.claude/youtube/voice.md`. If it doesn't exist, ask who the video is for and keep going.
2. Use the script or transcript if there is one. Describe what the video really covers.
3. Never invent a number, a result, a link or a source.

## The description

- **The first two lines are the only ones most people read.** They show above "...more" and they
  are the search snippet. Say what the video gives them, in the words they'd type to find it.
- Then the link or the resource, if there is one, so it sits above the fold.
- Then the chapters (`/yt-chapters` writes them).
- Then the longer version: what's covered, who it's for, what it assumes they already know.

## Tags, honestly

Tags are a weak signal, and YouTube says they matter most for words people often misspell. Use
them for spellings, tool names and the short forms people type, then stop. Fifteen is plenty.
Stuffing tags that have nothing to do with the video breaks YouTube's rules.

## The search test

Before handing anything over, write the three searches this video should win. Check that the title
and the first two lines of the description contain the words in those searches. If they don't, the
problem is the title, not the description: say so and suggest one fix.

## What to hand back

```
SEARCHES IT SHOULD WIN
1. ...   2. ...   3. ...

DESCRIPTION
(the first two lines)
(the link)
(chapters, or "add chapters with /yt-chapters")
(the longer version)

TAGS
tag, tag, tag
```

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
