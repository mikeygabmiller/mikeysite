#!/usr/bin/env python3
"""chapters.py - YouTube chapters from a timestamped transcript.

    python3 chapters.py transcript.srt             # .srt, .vtt, .sbv, whisper .json
    python3 chapters.py transcript.txt             # YouTube's "Show transcript", copied and pasted
    python3 chapters.py transcript.srt --target 8 --json   # about 8 chapters (default: one per ~2 minutes)

Prints a block you can paste straight into a video's description. YouTube's own rules are checked
here rather than assumed: the list must start at 0:00, needs at least three chapters, and each one
must be at least 10 seconds long. A block that breaks any of those silently does not become
chapters, which is why this checks instead of trusting.

Boundaries come from the pauses you actually took between sections, scored by how long the pause
was and how much the vocabulary changes across it. The titles it prints are the words that set each
section apart from the rest of the video: a first draft to rewrite, not the final wording.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True          # keep the skill folders clean
for _p in (os.path.join(HERE, "..", "yt-edit"), os.path.expanduser("~/.claude/skills/yt-edit")):
    if os.path.exists(os.path.join(_p, "deadair.py")):
        sys.path.insert(0, _p)
        break
try:
    from deadair import read_transcript, clock  # noqa: E402  (one transcript reader for the pack)
except ImportError:
    sys.exit("chapters.py needs deadair.py from the yt-edit skill next to it. Install all 11 skills together.")

STOP = set("""
a about above actually after again against all almost also always am an and another any anyone
anything are aren around as at away back basically be because been before being below best better
between big bit both but by came can cannot can't come comes coming could couldn did didn didn't do
does doesn doesn't doing don don't done down during each either else enough even ever every
everybody everyone everything exactly few find first for from get gets getting give go goes going
gone gonna good got gotta great guy guys had hadn has hasn have haven having he he'd he'll her here
hers herself him himself his honestly how however i i'd i'll i'm i've if in instead into is isn it
it'd it'll it's its itself just keep kind know knew last least less let let's like likely literally
little look looking lot lots made make makes making many may maybe me mean means might mine more
most much must my myself need needs never new next nice no nobody none nor not nothing now of off
ok okay on once one ones only onto or other others our ours ourselves out over own part people
perhaps pretty probably put quite rather really right said same saw say saying says see seem seems
seen shall she she'd she'll should shouldn show so some somebody someone something sometimes sort
start started still stuff such super sure take talk talking tell than thank thanks that that's the
their theirs them themselves then there there's these they they'd they'll they're they've thing
things think thinking this those though thought through time times to today together too took
totally toward try trying two under until up upon us use used using very want wanted wants was
wasn way ways we we'd we'll we're we've well went were weren what what's whatever when where
whether which while who who's whole whom whose why will with within without won won't word words
work works would wouldn yeah yes yet you you'd you'll you're you've your yours yourself yourselves
um uh hmm mm oh ah wow cool awesome amazing literally obviously definitely
""".split())


def tokens(text):
    out = []
    for w in re.findall(r"[A-Za-z][A-Za-z'’]+", text):
        w = w.replace("’", "'")
        if w.lower().endswith("'s"):
            w = w[:-2]
        if "'" in w or len(w) < 4 or w.lower() in STOP:
            continue
        out.append(w)
    return out


def keywords(text):
    return {w.lower() for w in tokens(text)}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if a else 1)
    as_json = "--json" in a
    target = None
    if "--target" in a:
        try:
            target = max(3, int(a[a.index("--target") + 1]))
        except (IndexError, ValueError):
            sys.exit("--target needs a whole number of chapters, like --target 8")
    files, skip = [], False
    for x in a:
        if skip:
            skip = False
        elif x == "--target":
            skip = True
        elif not x.startswith("--"):
            files.append(x)
    if not files or not os.path.exists(files[0]):
        sys.exit(f"Can't find the transcript file{': ' + files[0] if files else ''}.")
    cues, _, _ = read_transcript(files[0])
    if len(cues) < 6:
        sys.exit("That transcript is too short to split into chapters. YouTube needs at least three, "
                 "each 10 seconds or longer.")
    dur = cues[-1][1]
    MIN = 10.0
    if target is None:
        target = min(12, max(3, round(dur / 120)))       # about one chapter every two minutes
    seg = dur / target
    gap_min = max(MIN, seg * 0.35)                        # no slivers: each chapter a fair share of the video
    cand = []
    for i in range(1, len(cues)):
        gap = max(0.0, cues[i][0] - cues[i - 1][1])
        kb = keywords(" ".join(c[2] for c in cues[max(0, i - 12):i]))
        ka = keywords(" ".join(c[2] for c in cues[i:i + 12]))
        shift = 1 - (len(kb & ka) / len(kb | ka)) if (kb | ka) else 0
        cand.append((gap * 1.6 + shift * 3.2, cues[i][0], i))
    # Aim for chapters of roughly even length, each one snapped to the most natural break near its
    # ideal spot: the longest pause where the vocabulary changes the most.
    picked = [0.0]
    for k in range(1, target):
        ideal = k * seg
        near = [c for c in cand if abs(c[1] - ideal) <= seg * 0.45
                and c[1] - picked[-1] >= gap_min and dur - c[1] >= gap_min]
        if near:
            picked.append(max(near)[1])

    # Title each chapter with the words that set it apart from the rest of the video, in the
    # casing the transcript used most ("YouTube", not "Youtube").
    every = {}
    casing = {}
    for c in cues:
        for w in tokens(c[2]):
            lw = w.lower()
            every[lw] = every.get(lw, 0) + 1
            casing.setdefault(lw, {})
            casing[lw][w] = casing[lw].get(w, 0) + 1
    chapters = []
    for n, t in enumerate(picked):
        end = picked[n + 1] if n + 1 < len(picked) else dur
        here = {}
        for c in cues:
            if t <= c[0] < end:
                for w in tokens(c[2]):
                    here[w.lower()] = here.get(w.lower(), 0) + 1
        ranked = sorted(here, key=lambda w: (-(here[w] * here[w] / every[w]), -here[w], w))
        strong = [w for w in ranked if here[w] >= 2] or ranked
        words = [max(casing[w], key=casing[w].get) for w in strong[:3]]
        title = " ".join(w if any(ch.isupper() for ch in w) else w.capitalize() for w in words) or "Section"
        chapters.append({"start": round(t, 2), "label": clock(t, False), "draft_title": title,
                         "seconds": round(end - t, 2)})
    ok = len(chapters) >= 3 and chapters[0]["start"] == 0 and all(c["seconds"] >= MIN for c in chapters)
    if as_json:
        print(json.dumps({"valid": ok, "chapters": chapters}, indent=1))
        return
    print()
    for c in chapters:
        print(f"  {c['label']} {c['draft_title']}")
    if ok:
        print(f"\n  {len(chapters)} chapters. Valid: starts at 0:00, three or more, each 10 seconds or longer.")
    else:
        print(f"\n  {len(chapters)} chapters. NOT VALID YET: YouTube needs three or more, a 0:00 first line, "
              "and 10 seconds or more each.")
    print("  Rewrite every title before you paste it: these are the words that set each part apart, not your words.\n")


if __name__ == "__main__":
    main()
