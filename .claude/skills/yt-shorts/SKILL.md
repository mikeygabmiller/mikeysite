---
name: yt-shorts
description: "Find the Shorts hiding inside a long YouTube video and write each one a new first line, scored before you post. Picks the moments that still make sense without the rest of the video, with timecodes. Use for /yt-shorts, \"cut this into Shorts\", \"clip this\", \"what should I clip\", \"repurpose this video\", or a long transcript and a request for short clips."
argument-hint: "[the video's transcript or link]"
---

# /yt-shorts

A Short cut from a long video isn't a clip of the best moment. It's a moment that **survives
without the video around it**, which is a much smaller set.

## Getting the transcript

It needs timestamps. Any format works: an `.srt` from their editor, or YouTube's **...more → Show
transcript** copied from the watch page. If Claude in Chrome is connected and the video is public,
open it and read the transcript from there (read only). To check a transcript parses, run
`python3 "${CLAUDE_SKILL_DIR}/../yt-edit/deadair.py" transcript.srt --json` (or the same file in
`~/.claude/skills/yt-edit/`).

## Picking

Find spans of 20 to 55 seconds where all three are true:

1. **It opens on a complete thought.** If the first sentence needs the minute before it, it's not a
   Short.
2. **There's a turn in it.** A claim, then something that complicates it or proves it.
3. **It ends on a line**, not a trail-off.

Rank them and show the top five with timecodes and their first line, so the user can drop one
without reading the whole transcript.

## Writing each one

- **A NEW first line.** The long video's line assumes context this viewer doesn't have. Write the
  replacement and score it:
  `python3 "${CLAUDE_SKILL_DIR}/../yt-script/hookscore.py" --hook "..."` (or
  `~/.claude/skills/yt-script/hookscore.py`).
- **On-screen text for the first two seconds**, in different words from the spoken line.
- **A loop**: what the last line sets up so the first line answers it on replay.
- **The crop**: what a 9:16 frame cuts out of a 16:9 shot, and whether that matters.

## What to hand back

```
SHORT 1   4:12 to 4:58   (46s)
New first line:  "..."   78 STRONG
On screen:       "..."
Ends on:         "..."   (loops into the first line because ...)
Crop:            fine / move the frame left to keep the screen in shot
```

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
