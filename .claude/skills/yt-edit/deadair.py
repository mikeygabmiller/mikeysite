#!/usr/bin/env python3
"""deadair.py - the cut list for a recording, from its transcript.

    python3 deadair.py transcript.srt                 # .srt, .vtt, .sbv or whisper .json
    python3 deadair.py transcript.txt                 # YouTube's "Show transcript", copied and pasted
    python3 deadair.py transcript.srt --floor 0.35    # trim pauses down to 0.35s instead of 0.45s
    python3 deadair.py transcript.srt --json

It finds three things and prints them as cuts, in timeline order:

  PAUSE   a gap between two spoken lines longer than the floor. It is trimmed from the MIDDLE so
          both sides keep a breath: cutting flush against speech is what makes a tightened take
          sound gasping. Cuts under a tenth of a second are left out, because nobody hears them.
  FILLER  a line that is nothing but filler ("um", "so yeah", "basically").
  RETAKE  a sentence started again. The first attempt is the cut. It is compared against the last
          line that was actually speech, because most retakes have an "um" between the attempts.

It does not touch the video. It prints the cuts and what they add up to, and you make them in
whatever editor you use. YouTube's "Show transcript" has start times only, so pauses cannot be
measured from it. Filler and retakes still can.
"""
import html, json, os, re, sys

FILLER_ONLY = re.compile(r"^[\s,.!?-]*((um+|uh+|er+|erm|ah+|hmm+|mm+|so|okay|ok|right|yeah|like|anyway|"
                         r"basically|actually|you know|i mean|let me see|hold on)[\s,.!?-]*)+$", re.I)
SOUND_ONLY = re.compile(r"^\s*[\[(][^\])]*[\])]\s*$")          # [Music], (laughs)
CUE = re.compile(r"(\d[\d:.,]*)\s*-->\s*(\d[\d:.,]*)")
SBV = re.compile(r"^\s*(\d+:\d{2}:\d{2}\.\d+),(\d+:\d{2}:\d{2}\.\d+)\s*$")
STAMP = re.compile(r"^\s*\[?((?:\d{1,2}:)?\d{1,2}:\d{2})\]?\s*$")
STAMP_LEAD = re.compile(r"^\s*\[?((?:\d{1,2}:)?\d{1,2}:\d{2})\]?\s*[-:\u2013\u2014]?\s+(\S.*)$")
SPOKEN_TIME = re.compile(r"^\d+ (hours?|minutes?|seconds?)(,? \d+ (hours?|minutes?|seconds?))*$", re.I)
TAG = re.compile(r"<[^>]*>")
WORDS_PER_SECOND = 2.5          # 150 words a minute, for the last line of a pasted transcript
MIN_CUT = 0.1


def parse_ts(s):
    """'00:01:02,500', '01:02.5', '1:02' or '62.5' -> seconds."""
    p = s.strip().replace(",", ".").split(":")
    if len(p) == 3:
        return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2])
    if len(p) == 2:
        return int(p[0]) * 60 + float(p[1])
    return float(p[0])


def clock(t, frac=True):
    """Seconds -> 1:02.50 (or 1:02:03.50 past an hour). frac=False rounds to whole seconds."""
    t = max(0.0, float(t))
    whole = int(t) if frac else int(round(t))
    cs = int(round((t - whole) * 100)) if frac else 0
    if cs >= 100:
        whole, cs = whole + 1, 0
    h, m, s = whole // 3600, whole % 3600 // 60, whole % 60
    base = f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
    return f"{base}.{cs:02d}" if frac else base


def clean(t):
    t = html.unescape(TAG.sub("", t)).replace("’", "'").replace("​", "")
    return re.sub(r"\s+", " ", t).strip()


def _from_json(d):
    if isinstance(d, dict):
        segs = d.get("segments") or d.get("chunks") or []
    else:
        segs = d
    out = []
    for s in segs if isinstance(segs, list) else []:
        if not isinstance(s, dict):
            continue
        if "start" in s and "end" in s:
            a, b = s["start"], s["end"]
        elif isinstance(s.get("timestamp"), (list, tuple)) and len(s["timestamp"]) == 2:
            a, b = s["timestamp"]
        else:
            continue
        if a is None or b is None:
            continue
        text = clean(s.get("text") or "")
        if text:
            out.append((float(a), float(b), text))
    return out


def _from_srt_vtt(raw):
    # Read cue by cue rather than splitting on blank lines: YouTube's own .vtt puts a line holding a
    # single space between the timing and the words, which looks like a blank line.
    blocks, cur = [], None
    for line in raw.split("\n"):
        m = CUE.search(line) if "-->" in line else None
        if m:
            cur = [m.group(1), m.group(2), []]
            blocks.append(cur)
        elif cur is not None:
            cur[2].append(line)
    out, prev = [], []
    for a, b, body in blocks:
        while body and not body[-1].strip():
            body.pop()
        if body and body[-1].strip().isdigit():
            body.pop()                                 # the next cue's number in an .srt
        try:
            a, b = parse_ts(a), parse_ts(b)
        except ValueError:
            continue
        text = [x for x in (clean(l) for l in body) if x]
        # YouTube's automatic captions roll: every cue repeats the line before it, and 10ms cues
        # repeat it again. Drop the repeat so each line is read once, the way it was said.
        if text and prev and text[0] == prev[-1] and (len(text) > 1 or b - a < 0.1):
            text = text[1:]
        if text:
            out.append((a, b, " ".join(text)))
            prev = text
    return out


def _from_sbv(raw):
    out = []
    for block in re.split(r"\n\s*\n", raw):
        lines = block.strip().split("\n")
        m = SBV.match(lines[0]) if lines else None
        if not m:
            continue
        text = " ".join(x for x in (clean(l) for l in lines[1:]) if x)
        if text:
            out.append((parse_ts(m.group(1)), parse_ts(m.group(2)), text))
    return out


def _from_pasted(raw):
    """YouTube's Show transcript, copied: a time on its own line (or at the start of one), then text."""
    starts = []
    for line in raw.split("\n"):
        s = line.strip()
        if not s:
            continue
        m = STAMP.match(s)
        if m:
            starts.append([parse_ts(m.group(1)), []])
            continue
        m = STAMP_LEAD.match(s)
        if m:
            starts.append([parse_ts(m.group(1)), [m.group(2)]])
            continue
        if SPOKEN_TIME.match(s):                        # "2 seconds", the screen-reader label
            continue
        if starts:
            starts[-1][1].append(s)
    out = []
    for i, (a, words) in enumerate(starts):
        text = clean(" ".join(words))
        if not text:
            continue
        nxt = starts[i + 1][0] if i + 1 < len(starts) else None
        b = nxt if (nxt is not None and nxt > a) else a + max(1.0, len(text.split()) / WORDS_PER_SECOND)
        out.append((a, b, text))
    return out if len(out) >= 2 else []


def read_transcript(path):
    """Returns (cues, has_end_times, kind). Each cue is (start_seconds, end_seconds, text)."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read().lstrip("﻿").replace("\r\n", "\n").replace("\r", "\n")
    first = raw.lstrip()[:1]
    if first in ("{", "["):
        try:
            return _from_json(json.loads(raw)), True, "whisper json"
        except ValueError:
            pass
    if "-->" in raw:
        return _from_srt_vtt(raw), True, "subtitles"
    if any(SBV.match(l) for l in raw.split("\n")[:50]):
        return _from_sbv(raw), True, "sbv subtitles"
    return _from_pasted(raw), False, "pasted transcript"


def load(path):
    """The cues alone, for chapters.py and retention.py."""
    return read_transcript(path)[0]


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower().replace("'", "")).split()


def is_speech(t):
    return bool(t.strip()) and not FILLER_ONLY.match(t) and not SOUND_ONLY.match(t)


def is_retake(first, second):
    """True when `second` starts the same sentence `first` started."""
    a, b = norm(first), norm(second)
    same = 0
    for x, y in zip(a, b):
        if x != y:
            break
        same += 1
    if same >= 4:
        return True
    # a short first attempt that the second one starts with: "So the thing is" -> "So the thing is, ..."
    return 3 <= len(a) <= 4 and b[:len(a)] == a


def find_cuts(cues, floor, has_end):
    cuts = []
    for i, (s, e, t) in enumerate(cues):
        if FILLER_ONLY.match(t):
            cuts.append({"kind": "FILLER", "start": s, "end": e, "why": f'"{t.strip()[:48]}"'})
        if i and has_end:
            gap = s - cues[i - 1][1]
            if gap > floor:
                keep = floor / 2
                a, b = round(cues[i - 1][1] + keep, 3), round(s - keep, 3)
                if b - a >= MIN_CUT:
                    cuts.append({"kind": "PAUSE", "start": a, "end": b, "why": f"a {gap:.2f}s gap"})
        if is_speech(t):
            j = i - 1
            while j >= 0 and not is_speech(cues[j][2]):
                j -= 1
            if j >= 0 and is_retake(cues[j][2], t):
                words = " ".join(norm(cues[j][2])[:5])
                cuts.append({"kind": "RETAKE", "start": cues[j][0], "end": cues[j][1],
                             "why": f'started again: "{words}"'})
    cuts = [c for c in cuts if c["end"] > c["start"]]
    cuts.sort(key=lambda c: (c["start"], c["kind"]))
    return cuts


def positional(args, takes_value):
    out, skip = [], False
    for x in args:
        if skip:
            skip = False
        elif x in takes_value:
            skip = True
        elif not x.startswith("--"):
            out.append(x)
    return out


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if a else 1)
    as_json = "--json" in a
    floor = 0.45
    if "--floor" in a:
        try:
            floor = float(a[a.index("--floor") + 1])
        except (IndexError, ValueError):
            sys.exit("--floor needs a number of seconds, like --floor 0.35")
    files = positional(a, {"--floor"})
    if not files or not os.path.exists(files[0]):
        sys.exit(f"Can't find the transcript file{': ' + files[0] if files else ''}. "
                 "Give the path to an .srt, .vtt, .sbv, whisper .json or a pasted transcript saved as .txt.")
    cues, has_end, kind = read_transcript(files[0])
    if not cues:
        sys.exit("No timestamps found in that file. This needs a transcript with times in it: an .srt or "
                 ".vtt from your editing app, or YouTube's Show transcript copied with its times.")
    dur = cues[-1][1]
    cuts = find_cuts(cues, floor, has_end)
    removed = sum(c["end"] - c["start"] for c in cuts)
    if as_json:
        print(json.dumps({"source": files[0], "kind": kind, "has_end_times": has_end, "duration": round(dur, 3),
                          "cuts": cuts, "removed": round(removed, 3), "out": round(dur - removed, 3)}, indent=1))
        return
    name = os.path.basename(files[0])
    print(f"\n  {name}   {clock(dur, False)} long, {len(cues):,} lines ({kind})"
          + (f", pauses trimmed to {floor}s" if has_end else ""))
    if not has_end:
        print("  This transcript has start times only, so pauses can't be measured. Filler and retakes are below.")
        print("  For pauses too, use an .srt or .vtt from your editing app.")
    print()
    for c in cuts:
        print(f"    {c['kind']:<7} {clock(c['start']):>10} -> {clock(c['end']):<10} {c['end'] - c['start']:5.2f}s   {c['why']}")
    if not cuts:
        print("    nothing to cut: no long pauses, filler lines or retakes found")
    parts = []
    for k, label in (("PAUSE", "pause"), ("FILLER", "filler line"), ("RETAKE", "retake")):
        ks = [c for c in cuts if c["kind"] == k]
        if ks:
            secs = sum(c["end"] - c["start"] for c in ks)
            parts.append(f"{len(ks)} {label}{'' if len(ks) == 1 else 's'} ({secs:.1f}s)")
    print(f"\n  {len(cuts)} cut{'' if len(cuts) == 1 else 's'}" + (": " + ", ".join(parts) if parts else ""))
    if cuts:
        print(f"  Removes {removed:.1f}s: {clock(dur, False)} in, {clock(dur - removed, False)} out "
              f"({removed / dur * 100 if dur else 0:.1f}% shorter). Check each cut against the footage: "
              "a transcript can't see a gesture or a laugh.")
    print()


if __name__ == "__main__":
    main()
