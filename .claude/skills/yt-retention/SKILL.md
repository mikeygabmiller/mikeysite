---
name: yt-retention
description: "Read a YouTube audience-retention export and find exactly where viewers leave, then say what to change: the hook leak in the opening, the cliffs (single moments people left at) and the slow slide through the middle. With a transcript it shows what was being said at each drop. Use for /yt-retention, \"why do people stop watching\", \"my retention is bad\", \"where do viewers drop off\", \"fix my pacing\", or a pasted retention chart, CSV or screenshot."
argument-hint: "[path to the retention export]"
---

# /yt-retention

The retention graph is the most honest feedback YouTube gives you. Almost nobody exports it.

## The tool

```bash
python3 "${CLAUDE_SKILL_DIR}/retention.py" retention.csv --duration 10:32
python3 "${CLAUDE_SKILL_DIR}/retention.py" retention.csv --duration 10:32 --transcript transcript.srt
python3 "${CLAUDE_SKILL_DIR}/retention.py" export.zip --duration 632      # the zip Studio downloads works too
```

If `${CLAUDE_SKILL_DIR}` isn't filled in, the folder is `~/.claude/skills/yt-retention/`. Python 3,
nothing else. `--duration` is the video's length (10:32 or 632). Always pass it: it turns
positions into timestamps. The transcript can be any format `/yt-edit` reads.

## Getting the file

In YouTube Studio, open **Insights** (called Analytics on some accounts) for the video, open the
audience retention chart in full (**See more**, or **Advanced Mode**), then **Export current view**
and pick CSV. Studio's menus move around. If the user can't find it, a screenshot of the retention
chart works: read the curve by eye and say clearly that the numbers are estimates.

Any export works if it has a column for where you are in the video (percent, seconds or m:ss) and
one for how many are still watching (percent or 0 to 1).

## Three different problems

- **HOOK LEAK**: what's lost in the opening (the first 30 seconds, or the first fifth of a short
  video). Under 25% is healthy. It's always the first thing to fix, and the fix is the first 15
  seconds of the script, never the edit. `/yt-script` rewrites it.
- **CLIFFS**: single steep drops after the opening. A cliff is a moment: a topic change with no
  signpost, a sponsor read, a long setup. With `--transcript` the tool prints what was being said
  there, which is what makes the report something you can act on. A drop in the last 5% is people
  leaving as it wraps up, which is normal.
- **SLIDE**: the steady loss through the middle, cliffs left out. A steady slide is pacing. The fix
  is cutting (`/yt-edit`), not rewriting.

## What to hand back

Name the ONE biggest leak and one change for it. Not a list of five. Give the rest only if asked.
If the hook leak is healthy and the slide is gentle, say the video is fine and the problem is
probably the title and thumbnail: send them to `/yt-package`.

## If Python is missing

If `python3` isn't found, or a Mac offers to install developer tools, ask the user to click
**Install**, wait, then run it again.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
