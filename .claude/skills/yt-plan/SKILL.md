---
name: yt-plan
description: "Plan the user's YouTube week around the hours they actually have, or run the whole week in one go. \"Run my YouTube this week\" plans the week, then writes the main video's script (/yt-script), its title and thumbnail plan (/yt-package) and drafts replies to the latest comments (/yt-comment), and ends with one checklist. Use for /yt-plan, \"run my YouTube this week\", \"do my YouTube for the week\", \"plan my week\", \"content calendar\", \"what should I post\", \"I don't know what to make next\"."
argument-hint: "[\"run my YouTube this week\", or what you want planned]"
---

# /yt-plan

A plan that doesn't fit the week is a list of regrets. This one is sized to the hours the user
really has, and it can do the work too.

Two modes:

- **Plan** ("plan my week", "what should I post"): the week as a table. Stop there.
- **Run** ("Run my YouTube this week", "do my YouTube for the week"): plan it, then do the writing
  for the week in one go, using the other skills in this pack.

## Before you start

1. Read `~/.claude/youtube/voice.md` (who they are, their channel, their format),
   `~/.claude/youtube/plan.md` (last week's plan, if there is one) and `~/.claude/youtube/swipe.md`
   (what's working in their niche, if it exists). Don't ask for anything these already answer.
2. Never invent a number or a result.

## Ask once

Ask only what you can't find, all in ONE message, and offer a default:

1. How many hours do you have for YouTube this week?
2. Is anything already half-made (footage, a script, an idea you're excited about)?
3. Which day do your videos usually do best? (If they don't know: YouTube Studio shows when their
   viewers are on YouTube. Don't assume a day.)

End with: "Or just say **go** and I'll use about 6 hours, start from scratch, and post on the same
day as your last upload." In run mode, if they say go, don't ask anything else for the rest of the
run.

## The shape of a week

- **One anchor.** The video the week is for. It gets most of the time and goes out on their best
  day. If nothing is half-made and there's no idea yet, find one: run `/yt-viral` on their niche
  first and take its MAKE THIS NEXT idea.
- **One cheap one.** Built from something that already exists: a clip, a reaction, a follow-up to
  last week's most-asked question in the comments.
- **Shorts from the anchor.** Three, cut from the long video, not written separately. `/yt-shorts`
  finds them once the anchor is filmed.

Three uploads in seven days, not seven. A plan that posts daily isn't one anyone keeps, and the
empty days are what let the full ones survive a bad week.

## Plan mode: what to hand back

A table (day, format, working title, the one thing it promises, what already exists for it), then
the honest line: how many hours this costs, and what to drop first if the week goes wrong. Save the
plan to `~/.claude/youtube/plan.md` (replace last week's).

## Run mode: "Run my YouTube this week"

Do these in order, without stopping to ask between steps:

1. **Plan the week** as above. Save it to `~/.claude/youtube/plan.md`, and start a week file in the
   folder this session is working in: `youtube-week-YYYY-MM-DD.md` (Monday's date).
2. **Script the anchor.** Run the `yt-script` skill with the anchor idea (with the Skill tool, or
   `youtube-agent:yt-script` if this pack was installed as a plugin). If the skill can't be
   called, open `~/.claude/skills/yt-script/SKILL.md` and follow it.
3. **Package it.** Run the `yt-package` skill on that script: title, thumbnail words, thumbnail
   plan.
4. **Draft the comment replies.** Run the `yt-comment` skill on their latest video. With Claude in
   Chrome it types each draft into its reply box and posts nothing. Without Chrome, ask them to
   paste the comments, or mark this step as waiting and finish the rest.
5. **Write everything into the week file**: the plan, both hooks with scores, the script, the
   title and thumbnail plan, and the drafted replies.

Then hand back one checklist, with a tick only for what really got done:

```
YOUR WEEK ON @handle
✓ /yt-plan      Week planned          Thursday: "the anchor's working title"
✓ /yt-script    Script written        hook 75 STRONG, about 6:30
✓ /yt-package   Title + thumbnail     "the title" + "THUMB WORDS"  100/100
✓ /yt-comment   Replies drafted       12 typed into reply boxes, none posted
Saved: youtube-week-2026-12-14.md
```

A step that didn't happen gets a cross and the reason (for example "✗ /yt-comment  Chrome isn't
connected: paste your comments and I'll draft them"). Then ask once: **ship it, or change it?**

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
