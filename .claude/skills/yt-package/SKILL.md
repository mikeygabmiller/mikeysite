---
name: yt-package
description: "Write a YouTube video's title and plan its thumbnail as one pair, then check the title: phone and desktop cut-offs, a thumbnail that repeats the title, vague words, too many capitals, no number. Use for /yt-package, \"title ideas\", \"what should I call this\", \"thumbnail text\", \"thumbnail idea\", \"my click-through rate is bad\", packaging a new video, or renaming an old one."
argument-hint: "[the video, or its script]"
---

# /yt-package

The title and the thumbnail are ONE unit. Writing them separately is why most packaging fails: the
thumbnail repeats the title, and half the click surface says the same thing twice.

## The tool

```bash
python3 "${CLAUDE_SKILL_DIR}/title.py" --title "Your First App in 10 Minutes, Zero Code" --thumb "NO CODING?"
python3 "${CLAUDE_SKILL_DIR}/title.py" titles.txt --thumb "NO CODING?"      # one title per line, ranked
```

If `${CLAUDE_SKILL_DIR}` isn't filled in, the folder is `~/.claude/skills/yt-package/`. Python 3,
nothing else. `--thumb` applies to every title in the run, so test a different thumbnail in its own
run.

## Before you write

1. Read `~/.claude/youtube/voice.md`. If it doesn't exist, run `/yt-script` first to write it, or
   ask who the video is for and keep going.
2. Know what the video actually delivers. Use the script if there is one (this conversation, or the
   week file from `/yt-plan`). Never promise something the video doesn't do.
3. If `~/.claude/youtube/swipe.md` exists, read it. A title shape that's already beating its
   channel in this niche is worth borrowing, with the user's subject in it.
4. Never invent a number. "10 Minutes" has to be true of the video.

## What the tool checks, and why

- **60 characters** is where desktop search cuts a title, **about 40** is a phone feed. They fail
  differently: a desktop cut loses the end, a phone cut can lose the subject.
- **The thumbnail must not repeat the title.** Different words, same promise.
- **Three words at most on the thumbnail.** At feed size a fourth word is a gray smudge.
- **A number, a name or a date** beats any adjective. Spelled-out numbers count.
- **Two all-caps words is the limit** before it reads as spam. Names like GPT or SEO don't count.

## Write ten, keep three

Write ten titles, each a different angle. Run them all through `title.py` with the thumbnail text
you'd pair with the best one. Show the top three with their scores and the one issue on each. For
the winner, write the thumbnail plan.

## What to hand back

```
TITLE       Your First App in 10 Minutes, Zero Code        100/100
THUMBNAIL   "NO CODING?"
  Face:        what the expression is and why it matches the promise
  Framing:     what fills the frame and where the words sit
  Background:  what it does so the words still read at feed size
RUNNERS-UP  2. "..."  92/100  (the one issue)
            3. "..."  90/100  (the one issue)
```

Then one line: if they have the script, `/yt-seo` writes the description next.

## When it's part of "Run my YouTube this week"

Use the anchor video and the script from this week's `/yt-plan` run, ask nothing you can find in
plan.md or voice.md, add the result to the week file, and skip the closing question (the week asks
it once at the end).

## If Python is missing

If `python3` isn't found, or a Mac offers to install developer tools, ask the user to click
**Install**, wait, then run it again. Or check the rules above by hand and say you did.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
