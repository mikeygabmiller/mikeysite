---
name: yt-script
description: "Write a YouTube video script from a raw idea: five hooks from 21 proven video formats, each one scored before you film, then the full script with what's on screen for every beat. Also writes the user's voice.md for the YouTube skills from three of their videos. Use for /yt-script, \"write my next video\", \"script this\", \"I need a hook\", \"what should I say in the first 15 seconds\", \"write my voice.md for the YouTube skills\", or anyone about to record without a first line."
argument-hint: "[your video idea]"
---

# /yt-script

One idea in, a script people actually finish out.

## The tool

The hook scorer is in this skill's folder. Run it. Don't eyeball a hook.

```bash
python3 "${CLAUDE_SKILL_DIR}/hookscore.py" --hook "first hook" --hook "second hook" --hook "third hook"
python3 "${CLAUDE_SKILL_DIR}/hookscore.py" hooks.txt          # or one hook per line in a file
```

If `${CLAUDE_SKILL_DIR}` isn't filled in, the folder is `~/.claude/skills/yt-script/`. It needs
Python 3 and nothing else (see "If Python is missing" at the bottom).

It scores five things from 0 to 100 (SPECIFICITY, ADDRESS, STAKES, CURIOSITY, BREVITY) and gives a
verdict: STRONG at 72 and up, WORKABLE at 55, WEAK below. The verdict leans on the weakest of the
five on purpose, because a hook leaks at its weakest point. A low score is a reason to look again.
A high score is not a promise.

## Before you write

1. Read `~/.claude/youtube/voice.md`. It's how the user talks, who they talk to and what they won't
   claim. If it doesn't exist, write it first (next section). A script in the wrong voice is worse
   than no script, because they have to say it out loud.
2. If `~/.claude/youtube/swipe.md` exists, read it. Those are the outliers in their niche, and the
   best hooks borrow a shape that's already working.
3. Never invent a number, a result, a quote or a source. If a line needs a figure you don't have,
   ask for it or write the line without it.

## Writing voice.md (the first time, or when they ask)

When `~/.claude/youtube/voice.md` is missing, or the user says "write my voice.md for the YouTube
skills":

1. Ask once, in one message, for whatever you don't have yet: their channel (handle or link), who
   their videos are for, and three of their videos (links, or the transcripts pasted in).
2. Get the words they really say. If Claude in Chrome is connected (tools named
   `mcp__claude-in-chrome__*`), open each video, click **...more** under the title, then
   **Show transcript**, and read it. Only read: don't like, subscribe, comment or change anything.
   Without Chrome, ask them to do the same and paste each transcript in. A video with no captions
   has no transcript, so ask for another one.
3. Fill in `voice-template.md` from this folder, section by section, from what you read. Quote
   their real phrases. Save it to `~/.claude/youtube/voice.md` (make the folder if you need to).
4. Show them the file and ask one question: "What did I get wrong?" Fix it, then carry on with
   what they asked for.

## The shape

**The first 15 seconds is the whole job.** It does three things or the video leaks: confirms the
click the title promised, opens a question the viewer can't close, and proves the payoff exists.

1. **Hook.** Write FIVE, each on a different formula from `hooks.json` in this folder (21 formats
   that work, with when each one fails). Score all five with `hookscore.py`. Keep the top two and
   show both with their scores. Never hand over just one.
2. **The turn** (0:15 to 0:45). Say what the video will do in one sentence, then start doing it. No
   channel intro, no "before we get started", no subscribe ask. Those cause the drop at 0:30.
3. **The body.** One idea per beat. Every beat says what's ON SCREEN, not just what's said. A
   talking head with nothing to look at is a podcast.
4. **The payoff.** Deliver what the hook promised, clearly, and say you're delivering it: "that's
   the prompt, it's in the description".
5. **The close.** One ask. Not three.

## What to hand back

```
HOOKS (scored before you film)
1. "the hook"            75 STRONG    The Statistic
2. "the runner-up"       74 STRONG    The Question
Why #1: one line on why that formula fits this idea.

SCRIPT    about 6:30 at 150 words a minute
0:00  HOOK      "..."                       [ON SCREEN: ...]
0:15  THE TURN  "..."                       [ON SCREEN: ...]
0:45  BEAT 1    "..."                       [ON SCREEN: ...]
...
      PAYOFF    "..."                       [ON SCREEN: ...]
      CLOSE     "..."                       [ON SCREEN: ...]
```

Then offer the next step in one line: `/yt-package` for the title and thumbnail.

## When it's part of "Run my YouTube this week"

`/yt-plan` may run this skill as one step of the week. Then: take the anchor idea from
`~/.claude/youtube/plan.md`, don't ask anything you can answer from plan.md or voice.md, add the
script to the week file /yt-plan named, and skip the closing question (the week asks it once, at
the end).

## If Python is missing

If `python3` isn't found, or a Mac shows a box offering to install developer tools, tell the user to
click **Install**, wait until it finishes, then run the command again. If they'd rather not, score
the hooks by hand on the same five properties and say clearly that the scores are your estimate.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
