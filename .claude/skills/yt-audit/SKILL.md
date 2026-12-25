---
name: yt-audit
description: "Look over a whole YouTube channel (titles, thumbnails, the first 15 seconds, upload rhythm, its own outliers and retention) and end with the ONE fix that matters most this week. Use for /yt-audit, \"audit my channel\", \"why isn't my channel growing\", \"review my videos\", or a channel link."
argument-hint: "[@your-handle or channel link]"
---

# /yt-audit

An audit that lists twenty problems is a way of avoiding the one that matters. This one ends in ONE
fix.

## Before you start

1. Read `~/.claude/youtube/voice.md` for the channel and who it's for. If it isn't there, ask for
   the channel handle.
2. Never invent a number. Every figure in the audit comes from the channel itself or the user.
3. Only read. With Claude in Chrome, look at their channel and their videos, but don't change,
   like, comment on or delete anything, and stay out of settings.

## What to look at, in this order

1. **The channel's own outliers.** Run the outlier finder on the channel itself, with no minimum:
   `python3 "${CLAUDE_SKILL_DIR}/../yt-viral/swipe.py" @their-handle --min 0 --top 15` (or
   `~/.claude/skills/yt-viral/swipe.py`). The videos at the top beat their usual views. Those are
   what the audience is asking for. The bottom ones are what to stop making.
2. **The last ten titles, as a set.** Read them as a list, the way the channel page shows them. Do
   they promise different things? Check them with `../yt-package/title.py` (one per line in a file).
   A channel where every title has the same shape has a format problem, not a title problem.
3. **The thumbnails, at phone size.** Look at them small (in Chrome, or ask for a screenshot of the
   Videos tab). What still reads? If three of them can't be read at that size, that's the fix and
   nothing else matters yet.
4. **The first 15 seconds of the three newest videos.** Get the words (**...more → Show
   transcript**) and score the opening lines with `../yt-script/hookscore.py`. This is where most
   channels lose people.
5. **Upload rhythm.** Not how often: how steady. Six videos in one week and then nothing for a
   month is worse than one every two weeks, forever. The dates are in the swipe.py run.
6. **The retention shape**, if they can export it: `/yt-retention`.

## What to hand back

- **The one fix**, named, with exactly what to do this week.
- **Three things already working**, so they don't break them. Be specific. "Your energy is good" is
  not an observation.
- **What NOT to do yet**, and why.

Never open with praise you don't mean, and never end with a list of twenty things.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
