---
name: yt-chapters
description: "Write YouTube chapters from a video's transcript and check them against YouTube's own rules, so they actually show up on the video. Use for /yt-chapters, \"add chapters\", \"timestamps for my description\", \"break this video into sections\"."
argument-hint: "[path to the transcript]"
---

# /yt-chapters

## The tool

```bash
python3 "${CLAUDE_SKILL_DIR}/chapters.py" transcript.srt                 # .srt .vtt .sbv or whisper .json
python3 "${CLAUDE_SKILL_DIR}/chapters.py" transcript.txt                 # Show transcript, pasted into a file
python3 "${CLAUDE_SKILL_DIR}/chapters.py" transcript.srt --target 8      # about 8 chapters
```

If `${CLAUDE_SKILL_DIR}` isn't filled in, the folder is `~/.claude/skills/yt-chapters/`. It needs
Python 3 and the yt-edit skill installed next to it (it shares the transcript reader). By default
it aims for about one chapter every two minutes.

No transcript yet? On the watch page, **...more → Show transcript**, copy it all and save it as a
`.txt` file. Or export an `.srt` from their editing app.

## YouTube's rules

A list that breaks any of these doesn't become chapters at all. It just sits in the description:

- The first one starts at **0:00**.
- There are **at least three**.
- Each one is **at least 10 seconds** long.

The tool checks all three and says when a list isn't valid, so it never gets pasted broken.

## Rewrite every title

`chapters.py` is good at the BOUNDARIES: it picks the pauses where the subject changes, spread
through the video. The titles it prints are the words that set each part apart from the rest. They
are a first draft. Rewrite each one as the promise of that section, in the user's voice
(`~/.claude/youtube/voice.md`), three to five words.

Chapters are also a check on the video: if a section can't be named in five words, it's two
sections, or it's filler.

## What to hand back

The finished block, ready to paste into the description:

```
0:00 What this video does
1:12 The setup nobody shows you
...
```

Then one line saying it's valid (0:00 first, three or more, each 10 seconds or longer).

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
