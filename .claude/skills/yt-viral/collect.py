#!/usr/bin/env python3
"""collect.py - read YouTube channels' public video lists. No API key, no login, nothing to install.

    python3 collect.py @JeffSu @KevinStratvert https://www.youtube.com/@aiadvantage
    python3 collect.py @JeffSu --shorts                       # their Shorts instead of long videos
    python3 collect.py @JeffSu @mreflow --out collected.json  # save the list for swipe.py
    python3 collect.py --find "AI tutorials for beginners"    # channels in a niche, to pick from

For each channel it reads YouTube's public feed of that channel's newest 15 long videos (or Shorts),
with the exact view count and the date each one went up. swipe.py ranks them; you rarely need to run
this on its own, because `swipe.py @channel @channel ...` calls it for you.

It reads what any logged-out visitor can see, one channel at a time, at human speed. It never logs
in, never uses your account and never needs a password or a key. Plain Python 3, nothing else.
"""
import html, json, os, re, ssl, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")
HEADERS = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9",
           "Cookie": "SOCS=CAI"}                     # declines the cookie banner YouTube shows in Europe
CHANNEL_ID = re.compile(r"\b(UC[\w-]{22})\b")
CANONICAL = re.compile(r'<link rel="canonical" href="https://www\.youtube\.com/channel/(UC[\w-]{22})"')
VANITY = re.compile(r'"vanityChannelUrl":"https?://www\.youtube\.com/(@[^"]+)"')
CA_FILES = ["/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt"]


class Missing(Exception):
    pass


def _get(url, timeout=25, context=None, until=None):
    """Read a page. With `until` (a regex), stop as soon as it has been seen: a channel page is 1-3 MB
    and the part this needs is in the first third."""
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout, context=context) as r:
        if not until:
            return r.geturl(), r.read().decode("utf-8", "replace")
        buf = b""
        while True:
            chunk = r.read(262144)
            if not chunk:
                break
            buf += chunk
            if until.search(buf[-len(chunk) - 4096:].decode("utf-8", "ignore")):
                buf += r.read(262144)                 # the channel's name follows a few lines later
                break
        return r.geturl(), buf.decode("utf-8", "replace")


def fetch(url, timeout=25, until=None):
    """GET a public page. Falls back to the system's certificates, then to curl, when a fresh Python
    install can't check HTTPS certificates (a common gap with the python.org installer on a Mac)."""
    try:
        return _get(url, timeout, until=until)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise Missing(url)
        raise
    except urllib.error.URLError as e:
        if "CERTIFICATE" not in str(e).upper() and not isinstance(getattr(e, "reason", None), ssl.SSLError):
            raise
    for ca in CA_FILES:
        if os.path.exists(ca):
            try:
                return _get(url, timeout, ssl.create_default_context(cafile=ca), until)
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    raise Missing(url)
                raise
            except urllib.error.URLError:
                pass
    cmd = ["curl", "-sSL", "--max-time", str(timeout), "-A", UA, "-H", "Accept-Language: en-US,en;q=0.9",
           "-H", "Cookie: SOCS=CAI", "-w", "\n%{http_code} %{url_effective}", url]
    try:
        out = subprocess.run(cmd, capture_output=True, timeout=timeout + 5).stdout.decode("utf-8", "replace")
    except (OSError, subprocess.SubprocessError):
        raise RuntimeError("Python can't check YouTube's HTTPS certificate on this computer, and curl isn't "
                           "available. On a Mac, run 'Install Certificates.command' in your Python folder.")
    body, _, tail = out.rpartition("\n")
    code, _, final = tail.partition(" ")
    if code == "404":
        raise Missing(url)
    if not code.startswith("2"):
        raise RuntimeError(f"YouTube answered {code} for {url}")
    return final or url, body


def channel_url(ref):
    """'@handle', 'handle', a channel link, or a UC... id -> (url to read, channel id if already known)."""
    ref = ref.strip()
    m = CHANNEL_ID.search(ref)
    if m and ("/channel/" in ref or ref.startswith("UC")):
        return None, m.group(1)
    m = re.search(r"youtube\.com/(c|user)/([^/?#\s]+)", ref)
    if m:
        return f"https://www.youtube.com/{m.group(1)}/{m.group(2)}", None
    m = re.search(r"@([^/?#\s]+)", ref)
    handle = m.group(1) if m else ref.strip("/").split("/")[-1]
    return "https://www.youtube.com/@" + urllib.parse.quote(handle), None


CACHE = os.path.join(os.path.expanduser("~"), ".claude", "youtube", "channel-ids.json")


def _cache(update=None):
    """Handles already looked up, so a weekly run skips the slow channel page."""
    try:
        with open(CACHE, encoding="utf-8") as fh:
            known = json.load(fh)
    except (OSError, ValueError):
        known = {}
    if update:
        known.update(update)
        try:
            os.makedirs(os.path.dirname(CACHE), exist_ok=True)
            with open(CACHE, "w", encoding="utf-8") as fh:
                json.dump(known, fh, indent=1, ensure_ascii=False)
        except OSError:
            pass
    return known


def resolve(ref):
    """Returns (channel_id, name, handle)."""
    url, cid = channel_url(ref)
    if cid:
        return cid, None, None
    key = url.lower()
    hit = _cache().get(key)
    if hit and CHANNEL_ID.fullmatch(hit[0] or ""):
        return hit[0], hit[1], hit[2]
    cid, name, handle = _resolve_page(ref, url)
    _cache({key: [cid, name, handle]})
    return cid, name, handle


def _resolve_page(ref, url):
    given = re.search(r"@([^/?#\s]+)", ref)
    # With the handle in hand, stop reading at the channel id. Otherwise read on for the handle too.
    final, page = fetch(url, until=CANONICAL if given else VANITY)
    if "consent.youtube.com" in final or "consent.youtube.com" in page[:20000] and "ytInitialData" not in page:
        raise RuntimeError("YouTube showed its cookie-consent page instead of the channel. Open youtube.com once "
                           "in a browser on this network, or give the channel's /channel/UC... link instead.")
    m = (CANONICAL.search(page)
         or re.search(r'<meta itemprop="identifier" content="(UC[\w-]{22})"', page)
         or re.search(r'"externalId":"(UC[\w-]{22})"', page))
    if not m:
        raise Missing(url)
    name = re.search(r'<meta property="og:title" content="([^"]*)"', page)
    handle = VANITY.search(page)
    handle = urllib.parse.unquote(handle.group(1)) if handle else ("@" + given.group(1) if given else None)
    return m.group(1), html.unescape(name.group(1)) if name else None, handle


def _tag(entry, pattern):
    m = re.search(pattern, entry, re.S)
    return html.unescape(m.group(1).strip()) if m else None


def read_feed(channel_id, shorts=False):
    """The newest 15 long videos (or Shorts) on a channel, from YouTube's public feed."""
    playlist = ("UUSH" if shorts else "UULF") + channel_id[2:]
    filtered = False
    try:
        _, xml = fetch("https://www.youtube.com/feeds/videos.xml?playlist_id=" + playlist)
    except Missing:
        _, xml = fetch("https://www.youtube.com/feeds/videos.xml?channel_id=" + channel_id)
        filtered = True
    videos = []
    for entry in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        url = _tag(entry, r'<link rel="alternate" href="([^"]+)"') or ""
        is_short = "/shorts/" in url
        if filtered and is_short != shorts:
            continue
        views = _tag(entry, r'<media:statistics views="(\d+)"')
        videos.append({
            "channel": _tag(entry, r"<author>\s*<name>(.*?)</name>") or "",
            "title": _tag(entry, r"<title>(.*?)</title>") or "",
            "views": int(views) if views else 0,
            "url": url,
            "published": (_tag(entry, r"<published>(.*?)</published>") or "")[:10],
            "type": "short" if is_short else "video",
        })
    return videos


def collect(refs, shorts=False, log=None, pause=0.4):
    """Read every channel in `refs`. Returns (videos, problems)."""
    log = log or (lambda msg: print(msg, file=sys.stderr))
    videos, problems = [], []
    for n, ref in enumerate(refs):
        if n:
            time.sleep(pause)
        try:
            cid, name, handle = resolve(ref)
            got = read_feed(cid, shorts)
        except Missing:
            problems.append((ref, "couldn't find that channel: check the handle"))
            log(f"  {ref}: couldn't find that channel, check the handle")
            continue
        except Exception as e:  # network trouble on one channel shouldn't sink the rest
            problems.append((ref, str(e)))
            log(f"  {ref}: {e}")
            continue
        if not got:
            problems.append((ref, f"no {'Shorts' if shorts else 'long videos'} on that channel yet"))
            log(f"  {ref}: no {'Shorts' if shorts else 'long videos'} found")
            continue
        label = name or got[0]["channel"] or ref
        for v in got:
            v["channel"] = v["channel"] or label
            v["handle"] = handle or (ref if ref.startswith("@") else "")
        dates = sorted(v["published"] for v in got if v["published"])
        log(f"  {label}{' (' + handle + ')' if handle else ''}: {len(got)} {'Shorts' if shorts else 'videos'}"
            f"{', posted ' + dates[0] + ' to ' + dates[-1] if dates else ''}")
        videos.extend(got)
    return videos, problems


def subscribers(text):
    m = re.search(r"([\d.,]+)\s*(K|M|B|thousand|million|billion)?\s+subscribers?", text, re.I)
    if not m:
        return None
    n = float(m.group(1).replace(",", ""))
    mult = {"k": 1e3, "thousand": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9}
    return int(n * mult.get((m.group(2) or "").lower(), 1))


def find_channels(query, minimum=1000):
    """Channels YouTube's own search shows for the niche's words. Best effort: if YouTube changes the page
    and this can't read it, it says so and returns nothing."""
    url = "https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": query, "sp": "EgIQAg=="})
    _, page = fetch(url)
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", page, re.S)
    if not m:
        return []
    try:
        data = json.loads(m.group(1))
    except ValueError:
        return []
    found = []

    def walk(o):
        if isinstance(o, dict):
            r = o.get("channelRenderer")
            if isinstance(r, dict) and r.get("channelId"):
                blob = json.dumps(r)
                path = (((r.get("navigationEndpoint") or {}).get("browseEndpoint") or {}).get("canonicalBaseUrl") or "")
                found.append({"name": ((r.get("title") or {}).get("simpleText") or "").strip(),
                              "handle": urllib.parse.unquote(path.lstrip("/")) if path.startswith("/@") else "",
                              "channel_id": r["channelId"],
                              "subscribers": subscribers(blob)})
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(data)
    seen, out = set(), []
    for c in found:
        if c["channel_id"] in seen or (c["subscribers"] or 0) < minimum:
            continue
        seen.add(c["channel_id"])
        out.append(c)
    return out


def short_number(n):
    """397000 -> 397K, 40500 -> 40.5K, 1600000 -> 1.6M, 289500 -> 290K."""
    n = int(round(n))
    for size, suffix in ((10 ** 9, "B"), (10 ** 6, "M"), (10 ** 3, "K")):
        if n >= size * 0.9995:
            x = n / size
            s = f"{x:.0f}" if x >= 99.95 else f"{x:.1f}"
            return (s[:-2] if s.endswith(".0") else s) + suffix
    return f"{n:,}"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if a else 1)
    as_json = "--json" in a
    if "--find" in a:
        i = a.index("--find")
        query = " ".join(x for x in a[i + 1:] if not x.startswith("--")).strip()
        if not query:
            sys.exit('--find needs the niche in quotes, like --find "AI tutorials for beginners"')
        chans = find_channels(query)
        if as_json:
            print(json.dumps(chans, indent=1))
            return
        if not chans:
            print("\n  YouTube's search didn't come back in a form this can read. Name the channels yourself,\n"
                  "  or search YouTube for the niche and copy the channel links.\n")
            return
        print(f'\n  Channels YouTube shows for "{query}" (1,000+ subscribers):\n')
        for c in chans[:15]:
            subs = short_number(c["subscribers"]) + " subscribers" if c["subscribers"] else ""
            print(f"    {c['name'][:38]:<38} {c['handle'] or c['channel_id']:<28} {subs}")
        print()
        return
    out_path = None
    if "--out" in a:
        i = a.index("--out")
        if i + 1 >= len(a):
            sys.exit("--out needs a file name, like --out collected.json")
        out_path = os.path.expanduser(a[i + 1])
        del a[i:i + 2]
    shorts = "--shorts" in a
    refs = [x for x in a if not x.startswith("--")]
    if not refs:
        sys.exit("Give one or more channels: @handles, channel links or UC... ids.")
    print(f"\n  Reading {len(refs)} channel{'s' if len(refs) != 1 else ''} (public listings, no login):", file=sys.stderr)
    videos, problems = collect(refs, shorts)
    if out_path:
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            json.dump(videos, fh, indent=1, ensure_ascii=False)
        print(f"\n  Saved {len(videos)} videos to {out_path}\n", file=sys.stderr)
    elif as_json:
        print(json.dumps(videos, indent=1, ensure_ascii=False))
    else:
        print(f"\n  {len(videos)} videos read. Rank them with: python3 swipe.py "
              + " ".join(refs) + "\n", file=sys.stderr)
    if not videos:
        sys.exit(1)


if __name__ == "__main__":
    main()
