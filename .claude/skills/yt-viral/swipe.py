#!/usr/bin/env python3
"""swipe.py - the outlier finder. Ranks videos by how far each one beat its OWN channel's usual views.

    python3 swipe.py @JeffSu @KevinStratvert @aiadvantage         # reads the channels for you, no API key
    python3 swipe.py @JeffSu @mreflow --shorts                     # Shorts against Shorts
    python3 swipe.py collected.json                                # or a list you already have
    python3 swipe.py @a @b @c --min 2 --top 10 --out swipe.md      # save the swipe file as markdown
    python3 swipe.py @a @b @c --json

Raw view counts rank channel size, not ideas. A 400K video on a channel that usually gets 2M is a
flop. A 400K video on a channel that usually gets 40K is the thing worth studying. So every video is
scored as a multiple of its own channel's median, and a channel needs at least four videos for that
median to mean anything. Long videos and Shorts are never mixed in one median.

A video under a week old is still climbing, so it is left out of its channel's median (it still gets
ranked, with its age shown). A list you bring yourself works too: one object per video with at
least "channel", "title" and "views".

The formula comes from the yt-script skill's hooks.json, matched against the TITLE. It is a judgment
about the words on screen, not a claim about why the video worked.
"""
import datetime, json, math, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True          # keep the skill folder clean

QUOTES = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"'})
ACRONYMS = {"API", "GPT", "SEO", "CEO", "USA", "DIY", "FAQ", "PDF", "AI", "AGI", "LLM", "IOS", "APP", "NBA", "NFL",
            "UFC", "ROI", "CRM", "SAAS", "URL", "VPN", "CPU", "GPU", "RAM", "SSD", "USB", "HDR", "MVP", "NYC", "UGC"}
UNITS = (r"seconds?|minutes?|mins?|hours?|days?|weeks?|months?|years?|examples?|ways?|tips?|tools?|things?|steps?|"
         r"mistakes?|prompts?|apps?|ideas?|hacks?|features?|skills?|lessons?|rules?|reasons?|secrets?|tricks?|habits?|"
         r"questions?|uses?|websites?|sites?|plugins?|settings?|shortcuts?|signs?|levels?|people|videos?|projects?")
NUMBER = re.compile(r"(?<![\w-])(\$?\d[\d,.]*%?)(?:\s+(?:[\w'-]+\s+){0,2}?(" + UNITS + r")\b)?", re.I)
WORD_NUMBER = re.compile(r"\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|"
                         r"fifty|hundred|thousand|million)\b", re.I)
# Title traits worth checking across the top videos: (what they do, test)
TRAITS = [
    ("put a number in the title", None),
    ("promise a time", re.compile(r"\b\d+[- ]?(seconds?|minutes?|mins?|hours?|days?)\b", re.I)),
    ("open with How", re.compile(r"^how\b", re.I)),
    ("end on a question", re.compile(r"\?\s*$")),
    ("talk to the viewer as you", re.compile(r"\byou(r|'re|rself)?\b", re.I)),
    ("tell it in first person", re.compile(r"\b(i|i'm|i've|my|we|our)\b", re.I)),
    ("add an aside in brackets", re.compile(r"[(\[][^)\]]+[)\]]")),
    ("split the title with a colon or dash", re.compile(r":\s|\s[-\u2013\u2014|]\s")),
    ("use a superlative", re.compile(r"\b(best|worst|only|ultimate|biggest|fastest|easiest|smartest|most \w+)\b", re.I)),
    ("call out beginners", re.compile(r"\b(beginners?|newbies?|everyday people|dummies|non-coders?|from scratch)\b", re.I)),
    ("say free", re.compile(r"\bfree\b", re.I)),
    ("name the year", re.compile(r"\b20[2-3]\d\b")),
    ("shout one word in capitals", None),
]


def load_formulas():
    for p in (os.path.join(HERE, "..", "yt-script", "hooks.json"),
              os.path.expanduser("~/.claude/skills/yt-script/hooks.json")):
        if os.path.exists(p):
            with open(p, encoding="utf-8") as fh:
                return json.load(fh)["hooks"]
    return []


FORMULAS = load_formulas()


def classify(title):
    """The formula whose patterns match the title most. Ties go to the one listed first in hooks.json."""
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, title, re.I))
        if n > hits:
            best, hits = f, n
    if not best:
        return "no formula matched"
    if best["id"] == "the-question" and not title.rstrip().endswith("?") and re.match(r"how\b", title, re.I):
        return "How-to"                      # "How to use X", "How I edit": a tutorial title, not a question
    return best["name"]


def short(n):
    """397000 -> 397K, 40500 -> 40.5K, 1600000 -> 1.6M."""
    n = int(round(n))
    for size, suffix in ((10 ** 9, "B"), (10 ** 6, "M"), (10 ** 3, "K")):
        if n >= size * 0.9995:
            x = n / size
            s = f"{x:.0f}" if x >= 99.95 else f"{x:.1f}"
            return (s[:-2] if s.endswith(".0") else s) + suffix
    return f"{n:,}"


def as_int(v):
    if isinstance(v, (int, float)):
        return int(v)
    digits = re.sub(r"[^\d]", "", str(v or ""))
    return int(digits) if digits else 0


def as_date(v):
    s = str(v or "")
    m = re.match(r"(\d{4})-?(\d{2})-?(\d{2})", s)
    if not m:
        return None
    try:
        return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def normalize(rows):
    out = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        url = r.get("url") or r.get("webpage_url") or ""
        title = str(r.get("title") or "").translate(QUOTES).strip()
        if not title:
            continue
        out.append({
            "channel": str(r.get("channel") or r.get("uploader") or r.get("channel_name") or "?"),
            "handle": r.get("handle") or "",
            "title": title,
            "views": as_int(r.get("views", r.get("view_count"))),
            "url": url,
            "published": as_date(r.get("published") or r.get("upload_date")),
            "type": r.get("type") or ("short" if "/shorts/" in url else "video"),
        })
    return out


def number_in(title):
    m = NUMBER.search(title)
    if m:
        figure = m.group(1).rstrip(".,")
        return f"{figure} {m.group(2).lower()}" if m.group(2) and not figure.endswith("%") else figure
    m = WORD_NUMBER.search(title)
    return m.group(1).lower() if m else None


def shouted(title):
    for w in title.split():
        core = re.sub(r"[^\w]", "", w)
        if len(core) > 2 and core.isupper() and not re.search(r"\d", core) and core not in ACRONYMS:
            return core
    return None


def trait_hit(name, test, title):
    if name == "put a number in the title":
        return number_in(title)
    if name == "shout one word in capitals":
        return shouted(title)
    m = test.search(title)
    if not m:
        return None
    return m.group(0).strip().lower() if name != "add an aside in brackets" else m.group(0)


def shared_traits(top, everything):
    n = len(top)
    need = max(2, math.ceil(0.6 * n))
    found = []
    for name, test in TRAITS:
        hits = [h for h in (trait_hit(name, test, v["title"]) for v in top) if h]
        if len(hits) < need:
            continue
        base = sum(1 for v in everything if trait_hit(name, test, v["title"])) / max(1, len(everything))
        if len(hits) / n - base < 0.15:
            continue                     # most titles do this anyway, so it isn't what set these apart
        found.append({"trait": name, "count": len(hits), "of": n, "examples": hits, "base_rate": round(base, 3)})
    found.sort(key=lambda t: (-t["count"], t["base_rate"]))
    return found[:3]


def rank(videos, lo, today):
    groups = {}
    for v in videos:
        if v["views"] > 0:
            groups.setdefault((v["channel"], v["type"]), []).append(v)
    out, thin = [], []
    for (ch, kind), vids in groups.items():
        for v in vids:
            v["age_days"] = (today - v["published"]).days if v["published"] else None
        settled = [v for v in vids if v["age_days"] is None or v["age_days"] >= 7]
        base = settled if len(settled) >= 4 else vids
        if len(base) < 4:
            thin.append((ch, len(vids)))
            continue
        med = round(statistics.median(v["views"] for v in base))
        for v in vids:
            m = v["views"] / med if med else 0
            out.append(dict(v, median=med, multiple=round(m, 2), formula=classify(v["title"]),
                            published=v["published"].isoformat() if v["published"] else None))
    ranked = sorted(out, key=lambda r: (-r["multiple"], -r["views"]))
    return [r for r in ranked if r["multiple"] >= lo], ranked, thin


def age_note(days):
    if days is None:
        return ""
    if days < 7:
        return f"{days} day{'s' if days != 1 else ''} old, still climbing"
    if days < 60:
        return f"{days // 7} week{'s' if days >= 14 else ''} old"
    if days < 730:
        return f"{days // 30} months old"
    return f"{days // 365} years old"


def markdown(read, chans, lo, outliers, traits, kind, today):
    lines = [f"# Swipe file: outliers in your niche", "",
             f"Read {read} {kind} from {chans} channel{'s' if chans != 1 else ''} on {today.isoformat()}. Ranked by "
             f"how far each one beat its own channel's usual views."
             + (f" {len(outliers)} beat it by {lo:g}x or more." if lo > 0 else ""), "",
             "| Beat its channel by | Title | Views | Usually | Channel | Formula |", "|---|---|---|---|---|---|"]
    for r in outliers:
        title = r["title"].replace("|", "/")
        link = f"[{title}]({r['url']})" if r["url"] else title
        lines.append(f"| {r['multiple']:.1f}x | {link} | {short(r['views'])} | {short(r['median'])} | "
                     f"{r['channel']} | {r['formula']} |")
    if traits:
        lines += ["", "## What the top ones share", ""]
        for t in traits:
            lines.append(f"- {t['count']} of the {t['of']} {t['trait']} ({', '.join(t['examples'])}). "
                         f"{t['base_rate'] * 100:.0f}% of everything read does.")
    return "\n".join(lines) + "\n"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if a else 1)
    opts, pos, i = {}, [], 0
    while i < len(a):
        if a[i] in ("--min", "--top", "--out"):
            if i + 1 >= len(a):
                sys.exit(f"{a[i]} needs a value")
            opts[a[i]] = a[i + 1]
            i += 2
            continue
        if a[i].startswith("--"):
            opts[a[i]] = True
        else:
            pos.append(a[i])
        i += 1
    try:
        lo = float(opts.get("--min", 2.0))
        top_n = max(1, int(opts.get("--top", 5)))
    except ValueError:
        sys.exit("--min takes a multiple like 2 or 1.5, and --top a whole number like 5")
    shorts = "--shorts" in opts
    problems = []
    if len(pos) == 1 and os.path.isfile(pos[0]):
        with open(pos[0], encoding="utf-8") as fh:
            data = json.load(fh)
        rows = data.get("videos", []) if isinstance(data, dict) else data
    elif pos:
        import collect
        print(f"\n  Reading {len(pos)} channel{'s' if len(pos) != 1 else ''} (public listings, no login):",
              file=sys.stderr)
        rows, problems = collect.collect(pos, shorts)
    else:
        sys.exit("Give channels (@handles or links) or a .json list of videos.")
    videos = normalize(rows)
    if not videos:
        sys.exit("No videos to rank." + (" Check the channel handles." if problems else ""))
    today = datetime.date.today()
    outliers, ranked, thin = rank(videos, lo, today)
    read = sum(1 for v in videos if v["views"] > 0)
    chans = len({v["channel"] for v in videos if v["views"] > 0})
    kind = "Shorts" if shorts or all(v["type"] == "short" for v in videos) else "videos"
    top = outliers[:top_n]
    traits = shared_traits(top, ranked) if len(top) >= 3 else []
    formulas = {}
    for r in outliers:
        formulas[r["formula"]] = formulas.get(r["formula"], 0) + 1
    if "--out" in opts:
        path = os.path.expanduser(str(opts["--out"]))
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(markdown(read, chans, lo, outliers, traits, kind, today))
    if "--json" in opts:
        print(json.dumps({"read": read, "channels": chans, "min": lo, "outliers": outliers, "top_share": traits,
                          "formulas": formulas, "skipped_thin_channels": thin,
                          "problems": [{"channel": c, "error": e} for c, e in problems]}, indent=1, ensure_ascii=False))
        return
    print(f"\n  Read {read} {kind} from {chans} channel{'s' if chans != 1 else ''}.\n")
    print("  OUTLIERS IN YOUR NICHE" if chans > 1 else "  OUTLIERS ON THIS CHANNEL")
    print("  Ranked by how far each one beat its channel's usual views."
          + (f" {len(outliers)} beat it by {lo:g}x or more." if lo > 0 else "") + "\n")
    for r in top:
        bits = [f"{short(r['views'])} views, usually {short(r['median'])}", r["channel"], r["formula"]]
        note = age_note(r["age_days"])
        if note:
            bits.append(note)
        print(f"  {r['multiple']:5.1f}x  {r['title']}")
        print(f"          {'   '.join(bits)}")
        if r["url"]:
            print(f"          {r['url']}")
    if not outliers:
        print(f"    Nothing beat its channel by {lo:g}x. Try --min 1.5, or add more channels.")
    if top and len(top) >= 3:
        print(f"\n  WHAT THE TOP {len(top)} SHARE")
        for t in traits:
            print(f"    {t['count']} of the {t['of']} {t['trait']} ({', '.join(t['examples'])}). "
                  f"{t['base_rate'] * 100:.0f}% of all {read} do.")
        if not traits:
            print("    No one pattern: nothing in these titles is much more common than in everything else read.")
            print("    Treat them as separate ideas, not one formula.")
    if len(outliers) > len(top):
        print(f"\n  Showing the top {len(top)} of {len(outliers)}. Add --top {len(outliers)} to see them all.")
    if formulas:
        print("  Formulas among the outliers: " + ", ".join(
            f"{f} {n}" for f, n in sorted(formulas.items(), key=lambda x: (-x[1], x[0]))))
    if thin:
        print(f"\n  Skipped {len(thin)} channel{'s' if len(thin) != 1 else ''} with under 4 videos to compare: "
              + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    if problems:
        print("  Couldn't read: " + "; ".join(f"{c} ({e})" for c, e in problems))
    if "--out" in opts:
        print(f"  Saved the swipe file to {os.path.expanduser(str(opts['--out']))}")
    print()


if __name__ == "__main__":
    main()
