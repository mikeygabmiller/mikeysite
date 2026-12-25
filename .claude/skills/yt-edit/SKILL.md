---
name: yt-edit
description: "Turn a raw recording's transcript into a cut list with timecodes: long pauses, filler lines and retakes, plus how much shorter the video gets. Reads .srt, .vtt, .sbv, whisper .json, or YouTube's Show transcript pasted in. Use for /yt-edit, \"edit this\", \"cut the dead air\", \"tighten this video\", \"I rambled\", \"find my retakes\", or any request to shorten footage from a transcript."
argument-hint: "[path to the transcript]"
---

# /yt-edit

A cut list from a timestamped transcript. It prints the cuts. The user makes them in their editor.

## The tool

```bash
python3 "${CLAUDE_SKILL_DIR}/deadair.py" transcript.srt                 # .srt .vtt .sbv or whisper .json
python3 "${CLAUDE_SKILL_DIR}/deadair.py" transcript.txt                 # Show transcript, pasted into a file
python3 "${CLAUDE_SKILL_DIR}/deadair.py" transcript.srt --floor 0.35    # tighter: trim pauses to 0.35s
python3 "${CLAUDE_SKILL_DIR}/deadair.py" transcript.srt --json
```

If `${CLAUDE_SKILL_DIR}` isn't filled in, the folder is `~/.claude/skills/yt-edit/`. Python 3,
nothing else.

## Getting a transcript

Ask which of these the user can do, easiest first. Never guess at timings.

1. **From their editing app.** Most editors can export captions or subtitles as an `.srt` file.
   This is the best one: it has start and end times, so pauses can be measured.
2. **From YouTube.** Upload the raw video as unlisted, wait for captions, then on the watch page
   click **...more** under the title, then **Show transcript**, select it all and copy it. Save the
   paste as a `.txt` file (or paste it into chat and save it for them). This has start times only,
   so it finds filler and retakes but not pauses.
3. **Whisper**, if they already have it installed. Its `.json` or `.srt` output works as is.

## What it finds

- **PAUSE**: a gap longer than the floor (0.45 seconds by default), trimmed from the MIDDLE so both
  sides keep a breath. Cutting flush against speech is what makes a tight edit sound gasping.
  Trims under a tenth of a second are skipped, because nobody hears them.
- **FILLER**: a line that's nothing but "um", "so yeah", "basically".
- **RETAKE**: a sentence started again. The first attempt is the cut. It's compared with the last
  line that was real speech, because most retakes have an "um" between the two attempts.

## What to hand back

The summary first (how many cuts of each kind, how much time it saves, the runtime before and
after), then the retakes, because those matter most, then the full list. Offer it as a file in the
working folder if it's long.

## What it won't do

It doesn't touch the video and has no opinion about B-roll. A 20% cut on the report is 20% of the
SPEECH. If the video has a long silent demo, that number is off. Tell the user to check the cuts
against the footage before trusting the new runtime. On a two-person recording, a short "yeah" can
be the other person agreeing, not filler.

## If Python is missing

If `python3` isn't found, or a Mac offers to install developer tools, ask the user to click
**Install**, wait, then run it again.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
