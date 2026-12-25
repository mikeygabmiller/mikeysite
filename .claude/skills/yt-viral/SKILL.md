---
name: yt-viral
description: "The outlier finder. Finds the videos in the user's niche that got way more views than their channel normally gets, works out what the top ones share, and says exactly what to make next. Reads public YouTube listings with no API key, no login and nothing to install. Use for /yt-viral, \"my niche is...\", \"what's working in my niche\", \"find outliers\", \"find viral videos\", \"what should I make next\", \"why did this blow up\", competitor research, or a swipe file."
argument-hint: "[my niche is ...] or [@channel @channel ...]"
---

# /yt-viral

Raw view counts rank channel size, not ideas. A 400K video on a channel that usually gets 2M is a
flop. A 400K video on a channel that usually gets 40K is the one to study. So this ranks every video
by how far it beat **its own channel's usual views** (the median of its recent videos).

## The tools

```bash
python3 "${CLAUDE_SKILL_DIR}/swipe.py" @JeffSu @KevinStratvert @aiadvantage --top 5 --out ~/.claude/youtube/swipe.md
python3 "${CLAUDE_SKILL_DIR}/collect.py" --find "AI tutorials for beginners"     # channels in a niche
```

If `${CLAUDE_SKILL_DIR}` isn't filled in, the folder is `~/.claude/skills/yt-viral/`.

- **No API key, no login, nothing to install.** `swipe.py` reads each channel's public feed (what
  anyone sees logged out) with plain Python 3: its 15 newest long videos with their exact view
  counts and dates. `--shorts` reads Shorts instead. It never uses the user's account.
- It remembers each channel it has looked up in `~/.claude/youtube/channel-ids.json`, so the second
  run is quick.
- A list you already have works too: `swipe.py collected.json`, one object per video with
  `channel`, `title`, `views` (and `url`, `published` if you have them).

## Steps

1. **The niche.** From what the user typed ("my niche is home workouts for busy parents"), or the
   channel line in `~/.claude/youtube/voice.md`, or ask in one line.
2. **The channels.** 5 to 8 channels making the same kind of video for the same viewer. Use the ones
   the user names first. Otherwise run `collect.py --find "a few niche words"` and pick from its
   list, or use channels you know in the niche (the run will say if a handle doesn't exist). Mix
   sizes, and include a couple near the user's own size. Tell the user which ones you picked.
3. **Run it** with `--out ~/.claude/youtube/swipe.md`, so `/yt-script`, `/yt-package` and
   `/yt-plan` can use the results later. Each run replaces the file.
4. **Write MAKE THIS NEXT.** Take the outlier whose shape fits the user best (often #1, not always)
   and put the user's own subject into that shape for their viewer. Check the title with
   `python3 "${CLAUDE_SKILL_DIR}/../yt-package/title.py" --title "..."` (or
   `~/.claude/skills/yt-package/title.py`) and give it a first line scored with
   `../yt-script/hookscore.py`. Only suggest what they could really make this week.

## What to hand back

```
Read 90 videos from 6 channels.

OUTLIERS IN YOUR NICHE
9.8x  GPT-6 Astra: 20 Real Examples From Useful to Almost Impossible    397K views, usually 40.5K
6.7x  How ChatGPT Dots Can Change Your Life in 4 Minutes                272K views, usually 40.5K
...

WHAT THE TOP 5 SHARE
4 of the 5 put a number in the title (20 examples, 4 minutes, 99%, 80%). 45% of everything read does.

MAKE THIS NEXT
"Use Claude Code Better Than 99% of People"
The 6.6x video's shape, for people who've never coded.
```

Then offer: "Want me to script it? Say /yt-script."

## Reading it honestly

- The multiple is the signal. The formula next to each title is a judgment about the words in the
  title, matched against the 21 formulas in `../yt-script/hooks.json`. It isn't proof of why the
  video worked. Say so if the user leans on it.
- It's a small sample: 15 recent videos per channel. Older videos have had longer to collect views,
  so a two-week-old video at 3x is a stronger signal than a year-old one at 3x. A video under a week
  old is marked "still climbing".
- "What the top 5 share" only reports a pattern that's much more common in the top 5 than in
  everything read. If it says there's no one pattern, treat them as separate ideas.

## If it can't run

- **Python missing** (or a Mac offers to install developer tools): ask the user to click
  **Install**, wait, and run it again.
- **YouTube won't answer** (no internet, a work network, a cookie page): say what happened. If
  Claude in Chrome is connected, open each channel's Videos tab and read the titles and view counts
  from the page (read only), then save them as JSON and run `swipe.py` on that file. Otherwise ask
  the user to paste the titles and views.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
