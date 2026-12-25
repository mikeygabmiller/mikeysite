#!/usr/bin/env python3
"""retention.py - read a YouTube audience-retention export and find where people leave.

    python3 retention.py retention.csv --duration 10:32
    python3 retention.py retention.csv --duration 632 --transcript transcript.srt
    python3 retention.py export.zip                       # the zip YouTube Studio downloads works too
    python3 retention.py retention.csv --json

Getting the file: YouTube Studio -> Insights (Analytics on some accounts) -> the video -> the
audience retention chart -> See more -> Export current view. Any export works if it has a column for
where you are in the video (a percent, seconds, or m:ss) and one for the percent still watching.
Ratios from 0 to 1 work too.

It reports three different problems, because they have three different fixes:
  HOOK LEAK   what you lost in the opening: the first 30 seconds, or the first fifth of a short video
  CLIFFS      single steep drops after the opening, the moments people left at
  SLIDE       the steady bleed across the middle, with the cliffs left out

Give --duration so positions become timestamps. With --transcript it prints what you were saying at
each cliff, which is the version of this report you can act on without scrubbing the video.
"""
import csv, io, json, os, re, statistics, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
TIME = re.compile(r"^(\d+):(\d{2})(?::(\d{2}))?(?:\.\d+)?$")


def to_seconds(s):
    """'10:32', '1:02:03' or '632' -> seconds."""
    m = TIME.match(s.strip())
    if m:
        a, b, c = m.groups()
        return int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
    return float(s)


def clock(t):
    t = int(round(t))
    h, m, s = t // 3600, t % 3600 // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def parse_rows(text):
    """Every row with at least two numbers -> (position, retention, position_was_a_time)."""
    sample = text[:4096]
    try:
        delim = csv.Sniffer().sniff(sample, delimiters=",;\t").delimiter
    except csv.Error:
        delim = ","
    rows = []
    for r in csv.reader(io.StringIO(text), delimiter=delim):
        nums, timed = [], False
        for c in r:
            c = c.strip().strip('"').replace("%", "").strip()
            if not c:
                continue
            if TIME.match(c):
                nums.append(float(to_seconds(c)))
                timed = timed or not nums[:-1]
                continue
            c = c.replace(",", ".") if delim == ";" else c.replace(",", "")
            try:
                nums.append(float(c))
            except ValueError:
                pass
        if len(nums) >= 2:
            rows.append((nums[0], nums[1], timed))
    return rows


def load(path):
    if zipfile.is_zipfile(path):
        best = []
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if name.lower().endswith(".csv"):
                    rows = parse_rows(z.read(name).decode("utf-8-sig", "replace"))
                    if len(rows) > len(best):
                        best = rows
        return best
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        return parse_rows(fh.read())


def said_near(cues, t0, t1):
    """What was being said as people left: from just before the drop to its end, cut at a word."""
    text = " ".join(q[2] for q in cues if q[0] <= t1 + 1 and q[1] >= t0 - 3)
    return text if len(text) <= 110 else text[:110].rsplit(" ", 1)[0] + "..."


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if a else 1)
    as_json = "--json" in a
    opts, files, i = {}, [], 0
    while i < len(a):
        if a[i] in ("--duration", "--transcript"):
            if i + 1 >= len(a):
                sys.exit(f"{a[i]} needs a value")
            opts[a[i]] = a[i + 1]
            i += 2
            continue
        if not a[i].startswith("--"):
            files.append(a[i])
        i += 1
    if not files or not os.path.exists(files[0]):
        sys.exit(f"Can't find the retention file{': ' + files[0] if files else ''}.")
    dur = None
    if "--duration" in opts:
        try:
            dur = float(to_seconds(opts["--duration"]))
        except ValueError:
            sys.exit("--duration is the video's length, like --duration 10:32 or --duration 632")

    rows = sorted(load(files[0]), key=lambda r: r[0])
    if len(rows) < 8:
        sys.exit("Couldn't read at least 8 points from that file. It needs two columns: where in the video, "
                 "and the percent still watching.")
    xs = [r[0] for r in rows]
    ys = [r[1] for r in rows]
    timed = any(r[2] for r in rows)
    # Positions: a percent of the video (0-100), a ratio (0-1) or seconds. Retention: a percent or a ratio.
    if not timed and max(xs) <= 1.0001:
        xs = [x * 100 for x in xs]
    pct_axis = not timed and 99 <= max(xs) <= 100.5
    if max(ys) <= 1.5:
        ys = [y * 100 for y in ys]
    if xs[0] > 0:                      # some exports start one step in. Everyone who pressed play was there at 0.
        xs, ys = [0.0] + xs, [100.0] + ys
    if not pct_axis and dur is None:
        dur = max(xs)

    def secs(x):
        if not pct_axis:
            return x
        return x / 100.0 * dur if dur else None

    def axis(seconds):
        return seconds / dur * 100 if pct_axis else seconds

    if dur:
        hook_s = min(30.0, 0.2 * dur)
        hook_x = max(axis(hook_s), xs[1])        # a long video's export may not have a point that early
        hook_s = secs(hook_x)
        hook_label = f"by {clock(hook_s)}" + ("  (the export's first point)" if hook_s > 30.5 else "")
    else:
        hook_s, hook_x, hook_label = None, 10.0, "in the first 10% (give --duration to measure the first 30 seconds)"
    start = min(ys[0], 100.0)        # rewatches can push the first point past 100%
    hook_end = min((y for x, y in zip(xs, ys) if x <= hook_x), default=start)
    hook_leak = start - hook_end

    end_x = xs[-1] - (xs[-1] - xs[0]) * 0.05            # the last 5%: people leaving as it wraps up
    steps = [(xs[k - 1], xs[k], ys[k - 1] - ys[k]) for k in range(1, len(xs)) if xs[k - 1] >= hook_x]
    typical = statistics.median([max(0.0, d) for _, _, d in steps]) if steps else 0.0
    threshold = max(0.8, 3 * typical)
    cliffs, run = [], None
    for x0, x1, d in steps:
        if d >= threshold:
            if run and abs(run["to"] - x0) < 1e-9:
                run["to"], run["lost"] = x1, run["lost"] + d
            else:
                run = {"from": x0, "to": x1, "lost": d}
                cliffs.append(run)
        else:
            run = None
    cliffs.sort(key=lambda c: -c["lost"])
    cliffs = cliffs[:5]
    cliff_spans = [(c["from"], c["to"]) for c in cliffs]
    middle = [(x0, x1, d) for x0, x1, d in steps
              if x1 <= end_x and not any(f <= x0 < t for f, t in cliff_spans)]
    span = sum(x1 - x0 for x0, x1, _ in middle)
    bleed = sum(d for _, _, d in middle)
    if span and dur:
        slide = bleed / (secs(span) if pct_axis else span) * 60
        slide_unit = "per minute"
    elif span:
        slide = bleed / span * 10
        slide_unit = "per 10% of the video"
    else:
        slide, slide_unit = 0.0, "per minute"

    said = {}
    tr = opts.get("--transcript")
    if tr and os.path.exists(tr):
        for p in (os.path.join(HERE, "..", "yt-edit"), os.path.expanduser("~/.claude/skills/yt-edit")):
            if os.path.exists(os.path.join(p, "deadair.py")):
                sys.path.insert(0, p)
                break
        sys.dont_write_bytecode = True
        from deadair import load as load_cues  # noqa: E402
        cues = load_cues(tr)
        for c in cliffs:
            t0, t1 = secs(c["from"]), secs(c["to"])
            if t0 is not None:
                said[c["from"]] = said_near(cues, t0, t1)

    out_cliffs = []
    for c in cliffs:
        t = secs(c["from"])
        out_cliffs.append({"lost": round(c["lost"], 2), "at_seconds": round(t, 1) if t is not None else None,
                           "at_percent": round(c["from"] if pct_axis else (c["from"] / dur * 100 if dur else 0), 1),
                           "near_end": c["from"] >= end_x, "said": said.get(c["from"], "")})
    if as_json:
        print(json.dumps({"points": len(rows), "start": round(start, 2), "end": round(ys[-1], 2),
                          "duration": dur, "hook_window_seconds": hook_s, "hook_leak": round(hook_leak, 2),
                          "cliffs": out_cliffs, "slide": round(slide, 2), "slide_unit": slide_unit}, indent=1))
        return
    verdict = "healthy" if hook_leak < 25 else "leaking" if hook_leak < 40 else "severe"
    length = f", {clock(dur)} long" if dur else ""
    print(f"\n  {os.path.basename(files[0])}   {len(rows)} points, {ys[0]:.0f}% watching at the start, "
          f"{ys[-1]:.1f}% at the end{length}\n")
    print(f"  HOOK LEAK   {hook_leak:.1f}% gone {hook_label}   [{verdict}]")
    print("              Under 25% is healthy. If it's more, fix the first 15 seconds of the script before anything else.\n")
    print("  CLIFFS      the moments people left, biggest first")
    for c in out_cliffs:
        where = clock(c["at_seconds"]) if c["at_seconds"] is not None else f"{c['at_percent']:.0f}% in"
        note = "   (the last 5%: normal as a video wraps up)" if c["near_end"] else ""
        print(f"    -{c['lost']:4.1f}%  at {where:>8}{note}" + (f'   "{c["said"]}"' if c["said"] else ""))
    if not out_cliffs:
        print("    none: the loss after the opening is a steady slide, not single moments")
    print(f"\n  SLIDE       about {slide:.1f}% of viewers {slide_unit} across the middle, cliffs left out")
    print("              A steady slide is pacing, not content: cut the middle, don't rewrite it.\n")


if __name__ == "__main__":
    main()
