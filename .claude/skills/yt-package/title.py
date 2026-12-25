#!/usr/bin/env python3
"""title.py - lint a YouTube title and thumbnail pairing before you publish it.

    python3 title.py --title "..." --thumb "AI RAN IT"
    python3 title.py titles.txt --thumb "AI RAN IT"     # one title per line, ranked
    printf '%s\\n' "title one" "title two" | python3 title.py -
    python3 title.py --title "..." --json

The pairing is the unit, not the title. A title that repeats the thumbnail text wastes half the
click surface, and that is the single most common mistake this checks for.

Length: YouTube truncates around 60 characters on desktop search and around 40 on a mobile home
feed. Both limits are reported because they are different failures - a desktop truncation loses the
tail, a mobile one can lose the subject.
"""
import json, os, re, sys

DESKTOP, MOBILE, HARD = 60, 40, 100
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why"}
# Names and acronyms are written in capitals without shouting. Only emphasis counts toward the limit.
ACRONYMS = {"API","APIS","GPT","GPTS","SEO","CEO","CEOS","CFO","CTO","USA","NBA","NFL","NHL","MLB","UFC",
            "DIY","FAQ","PDF","ASMR","HTML","CSS","SQL","AWS","IBM","NASA","FBI","CIA","IRS","ATM","CPU",
            "GPU","RAM","SSD","USB","VPN","LLM","LLMS","ROI","KPI","CRM","ERP","SAAS","MVP","ETF","IPO",
            "NFT","NFTS","URL","PNG","JPG","MP3","MP4","HDR","OLED","LED","LCD","BMW","KFC","ESPN","HBO",
            "NYC","UGC","CTA","CTR","RPM","CPM","SMS","GIF","APP","AGI","OCR","TTS","IOS","USD","EUR","GBP"}
FIGURE = re.compile(r"(?<![\w-])\$?\d[\d,.]*%?")
WORD_NUMBERS = re.compile(r"\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
                          r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|"
                          r"seventy|eighty|ninety|hundred|thousand|million|billion)\b", re.I)
QUOTES = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"'})

def words(t): return re.findall(r"[a-z0-9']+", t.lower())

def shouting(t):
    out = []
    for w in t.split():
        core = re.sub(r"[^\w-]", "", w)
        if len(core) > 2 and core.isupper() and not re.search(r"\d", core) and core.upper() not in ACRONYMS:
            out.append(core)
    return out

def check(title, thumb=None):
    t = title.strip().translate(QUOTES)
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("length", f"{n} characters - YouTube's hard limit is {HARD}"))
    elif n > DESKTOP: issues.append(("length", f"{n} characters - desktop search cuts near {DESKTOP}"))
    else: good.append(f"{n} characters, inside the {DESKTOP}-character desktop cut")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("mobile", f'a mobile feed shows about "{head}..." - check the subject survives'))
    caps = shouting(t)
    if len(caps) > 2: issues.append(("shouting", f"{len(caps)} all-caps words - two is the ceiling before it reads as spam"))
    elif caps: good.append(f"{len(caps)} all-caps word{'s' if len(caps) > 1 else ''} for emphasis")
    v = [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} - swap for a number, a name or a date"))
    nums = FIGURE.findall(t) + [m.group(0).lower() for m in WORD_NUMBERS.finditer(t)]
    nums = [x.rstrip(".,") for x in nums if x.rstrip(".,")]
    if nums: good.append(f"carries a concrete figure ({', '.join(nums[:3])})")
    else: issues.append(("no-number", "no number or date in it - adding a real one is the most reliable single fix"))
    if t.endswith("?"): good.append("open question in the title")
    front = [w for w in words(t)[:3] if w not in STOP]
    if not front: issues.append(("front-load", "the first three words are all filler - move the subject forward"))
    if thumb:
        thumb = thumb.translate(QUOTES)
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"thumbnail repeats the title on {', '.join(sorted(shared))} - "
                                        "the thumbnail should say what the title does not"))
        else:
            good.append("thumbnail and title carry different words")
        if len(words(thumb)) > 4:
            issues.append(("thumb-length", f"{len(words(thumb))} words on the thumbnail - three is the ceiling at feed size"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}

def show(r):
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} chars   score {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    if a and a[0] in ("-h", "--help"):
        print(__doc__); sys.exit(0)
    thumb, titles = None, []
    while "--thumb" in a or "--title" in a:
        flag = "--thumb" if "--thumb" in a else "--title"
        i = a.index(flag)
        if i + 1 >= len(a) or not a[i + 1].strip():
            sys.exit(f'{flag} needs the text in quotes, like: {flag} "Your text here"')
        if flag == "--thumb": thumb = a[i + 1]
        else: titles.append(a[i + 1])
        del a[i:i + 2]
    if a and a[0] == "-":
        titles += [l for l in sys.stdin.read().splitlines() if l.strip()]
    elif a and os.path.exists(a[0]):
        with open(a[0], encoding="utf-8", errors="replace") as fh:
            titles += [l for l in fh.read().lstrip("﻿").splitlines() if l.strip()]
    elif a:
        sys.exit(f'Can\'t find {a[0]}. Give a file with one title per line, or use --title "your title".')
    if not titles:
        print(__doc__); sys.exit(1)
    rows = [check(t, thumb) for t in titles]
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
