#!/usr/bin/env python3
"""Final gate: schema sanity, link integrity, sitemap sync, entity consistency."""
import json, re, sys
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path("/home/user/mikeysite")
SKIP = {"mockups", "systems", "_disabled", "social", "print", "tools", "drafts"}  # _disabled/ is parked code, not served
# drafts/ holds blog posts written ahead (not served, see _config.yml); each is checked when it moves into blog/
# tools/ is excluded in _config.yml too; tools/blog-redirect/ is deployed to the old
# blog subdomain on Netlify, not to this site.
# social/ is the Instagram/Facebook kit, excluded in _config.yml. Its npm install
# drops vendor HTML into social/tools/node_modules that is not ours to police;
# the post copy gets its own em dash check in social/tools/render.cjs.
# print/ is the same arrangement for the door hanger: excluded in _config.yml,
# vendor HTML in print/tools/node_modules, and its own copy check (em dashes,
# unserved towns, "insured") in print/tools/build-door-hanger.cjs.
JSONLD = re.compile(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
                    re.DOTALL | re.IGNORECASE)
VOID = {'area','base','br','col','embed','hr','img','input','link','meta',
        'param','source','track','wbr'}

fails, warns = [], []

class Tags(HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]; s.bad=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.stack.append(t)
    def handle_endtag(s,t):
        if s.stack and s.stack[-1]==t: s.stack.pop()
        elif t in s.stack:
            while s.stack and s.stack.pop()!=t: pass

pages = [p for p in sorted(ROOT.rglob("*.html")) if p.relative_to(ROOT).parts[0] not in SKIP]

# --- entity consistency: the #business node must be identical everywhere ----
biz_fingerprints = {}
person_fingerprints = {}
for p in pages:
    rel = str(p.relative_to(ROOT))
    html = p.read_text(encoding="utf-8")
    blocks = JSONLD.findall(html)
    if not blocks:
        # A noindex page (the call page, /onbored/, and its /onboard/ alias)
        # is kept out of search on purpose, so it has no schema to check.
        if re.search(r'<meta name="robots" content="[^"]*noindex', html):
            continue
        warns.append(f"{rel}: no JSON-LD")
        continue
    if len(blocks) != 1:
        fails.append(f"{rel}: expected 1 JSON-LD block, found {len(blocks)}")
    try:
        d = json.loads(blocks[0])
    except json.JSONDecodeError as e:
        fails.append(f"{rel}: JSON-LD does not parse — {e}")
        continue
    if "@graph" not in d:
        fails.append(f"{rel}: JSON-LD is not a @graph")
        continue
    g = d["@graph"]
    ids = [n.get("@id") for n in g]
    for need in ("https://mikeysdetailing.com/#business",
                 "https://mikeysdetailing.com/#mikey",
                 "https://mikeysdetailing.com/#website"):
        if need not in ids:
            fails.append(f"{rel}: graph missing {need}")
    biz = next((n for n in g if n.get("@id","").endswith("#business")), None)
    per = next((n for n in g if n.get("@id","").endswith("#mikey")), None)
    if biz:
        # reviews/speakable legitimately vary; ignore them in the fingerprint
        f = {k: v for k, v in biz.items() if k not in ("review", "speakable")}
        biz_fingerprints.setdefault(json.dumps(f, sort_keys=True), []).append(rel)
    if per:
        person_fingerprints.setdefault(json.dumps(per, sort_keys=True), []).append(rel)

    # WebPage @id must match this page's canonical
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    if m:
        wp = next((n for n in g if n.get("@type") == "WebPage"), None)
        if wp and wp.get("url") != m.group(1):
            fails.append(f"{rel}: WebPage.url {wp.get('url')} != canonical {m.group(1)}")

    # tag balance
    t = Tags(); t.feed(html)
    if t.stack:
        warns.append(f"{rel}: unclosed tags {t.stack[:5]}")

if len(biz_fingerprints) != 1:
    fails.append(f"#business node differs across pages — {len(biz_fingerprints)} variants:")
    for fp, files in biz_fingerprints.items():
        fails.append(f"    {len(files)} page(s): {files[:3]}")
if len(person_fingerprints) != 1:
    fails.append(f"#mikey node differs across pages — {len(person_fingerprints)} variants")

# --- internal link integrity ------------------------------------------------
hrefs = set()
for p in pages:
    html = p.read_text(encoding="utf-8")
    for h in re.findall(r'href="(/[^"#?]*)"', html):
        hrefs.add(h)
for h in sorted(hrefs):
    if h.endswith(".js") or h.endswith(".xml") or h.endswith(".txt"):
        target = ROOT / h.lstrip("/")
    elif h.endswith("/"):
        target = ROOT / h.strip("/") / "index.html" if h != "/" else ROOT / "index.html"
    elif h.endswith(".html"):
        target = ROOT / h.lstrip("/")
    else:
        continue
    if not target.exists():
        fails.append(f"BROKEN internal link: {h} -> {target.relative_to(ROOT)}")

# --- sitemap sync -----------------------------------------------------------
sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
sm_urls = set(re.findall(r"<loc>(.*?)</loc>", sm))
canon = set()
for p in pages:
    m = re.search(r'<link rel="canonical" href="([^"]+)"',
                  p.read_text(encoding="utf-8"))
    if m: canon.add(m.group(1))
LEGAL = {"privacy-policy", "terms", "sms-opt-in"}
missing = {c for c in canon - sm_urls
           if not any(f"/{l}/" in c for l in LEGAL)}
if missing:
    warns.append(f"canonical URLs not in sitemap: {sorted(missing)}")
stale = sm_urls - canon
if stale:
    fails.append(f"sitemap lists URLs with no matching page: {sorted(stale)}")

# --- no em dashes anywhere a customer or a crawler can read -------------------
# Mikey's call, 2026-09-11: a dash used as punctuation is the single clearest
# tell that copy was written by a machine, and this site is one guy talking.
# Full stop, comma, colon or brackets, whichever the sentence actually wants.
# This runs over the served files including comments and JS strings, because a
# rule with no exceptions is the only kind that survives the next edit.
# The last alternative is the JS escape, written out: a "\u2014" in a script
# string turned into a dash in the note Mikey got, and slipped past the rest.
EM = re.compile(r"&mdash;|&#8212;|&#x2014;|\u2014|\\u2014")
served = [q for q in sorted(ROOT.rglob("*.html")) if q.relative_to(ROOT).parts[0] not in SKIP]
served += [ROOT / "llms.txt", ROOT / "robots.txt"]
dashed = []
for q in served:
    if not q.exists():
        continue
    for lineno, line in enumerate(q.read_text(encoding="utf-8").splitlines(), 1):
        if EM.search(line):
            dashed.append(f"{q.relative_to(ROOT)}:{lineno}: {line.strip()[:90]}")
if dashed:
    fails.append(f"em dash in served copy ({len(dashed)}), use a full stop, comma or colon:")
    for d in dashed[:12]:
        fails.append(f"    {d}")
    if len(dashed) > 12:
        fails.append(f"    ...and {len(dashed) - 12} more")

# --- prices: one price book, and nothing left over from the last one ----------
# The price book lives here and in the facts table in CLAUDE.md. Every range on
# the site is base + the calculator's size step: sedan +0, SUV/pickup +40,
# van/3-row +80. Condition (+30 / +60) and add-ons ride on top and are not in
# the published ranges. See PRICING.md for why and for the history.
PRICE_BOOK = {"Exterior Detail": 199, "Interior Detail": 249, "Full Detail": 369}
SIZE_STEPS = [0, 40, 80]
# Every price the site has retired. None of these may appear as "$NNN" in a
# served file or in a generator that prints the facts. $200 was the old
# interior base; the one legitimate "$200" left is a vacuum, not our price.
RETIRED = {"160", "240", "280", "299", "339", "379", "319", "349"}
RETIRED_OK = {"$200 cordless"}

home = (ROOT / "index.html").read_text(encoding="utf-8")
m = re.search(r"var PRICE = \{([^}]*)\}", home)
calc = {k: int(v) for k, v in re.findall(r"'([^']+)':(\d+)", m.group(1))} if m else {}
if calc != PRICE_BOOK:
    fails.append(f"quote calculator PRICE {calc} != price book {PRICE_BOOK}")
steps = [int(v) for v in re.findall(r'data-role="vehicle" data-value="(\d+)"', home)]
if steps != SIZE_STEPS:
    fails.append(f"quote calculator vehicle steps {steps} != {SIZE_STEPS}")
for name, v in PRICE_BOOK.items():
    if f'data-name="{name}" data-value="{v}"' not in home:
        fails.append(f"quote calculator card for {name} does not carry data-value={v}")
# The "#allservices" chooser was a second, separate estimator (a three-question
# quiz with its own SVC / SIZE price tables). It sat at $130/$160/$260 with
# +20/+40 sizes until 2026-09-27, below even the old book. Mikey had it taken
# out on 2026-11-09 (it repeated the quote calculator), so the rule is now that
# it stays out: a second estimator is a second copy of the price book to drift.
if re.search(r'<section id="allservices".*?var SVC = \{', home, re.S):
    fails.append("#allservices has an estimator of its own again: the quote calculator is the only one")

want = {n: (str(v), str(v + SIZE_STEPS[-1])) for n, v in PRICE_BOOK.items()}
for fp in biz_fingerprints:
    biz = json.loads(fp)
    for offer in biz.get("hasOfferCatalog", {}).get("itemListElement", []) + biz.get("makesOffer", []):
        nm = offer.get("itemOffered", {}).get("name")
        ps = offer.get("priceSpecification", {})
        if nm in want and (ps.get("minPrice"), ps.get("maxPrice")) != want[nm]:
            fails.append(f"#business offer {nm}: {ps.get('minPrice')}-{ps.get('maxPrice')} != {'-'.join(want[nm])}")

price_files = served + [ROOT / "social/tools/posts.cjs", ROOT / "social/tools/render.cjs",
                        ROOT / "print/tools/build-door-hanger.cjs", ROOT / "print/tools/build-postcard.cjs",
                        ROOT / "outreach/FLEET-EMAILS.md",
                        ROOT / "outreach/DIRECTORIES.md"]
OLD = re.compile(r"\$(\d{3})\b(?: cordless)?")
stale_prices = []
for q in price_files:
    if not q.exists():
        continue
    for lineno, line in enumerate(q.read_text(encoding="utf-8").splitlines(), 1):
        for hit in OLD.finditer(line):
            if hit.group(0) in RETIRED_OK:
                continue
            if hit.group(1) in RETIRED or hit.group(1) == "200":
                stale_prices.append(f"{q.relative_to(ROOT)}:{lineno}: {hit.group(0)}  {line.strip()[:80]}")
if stale_prices:
    fails.append(f"retired price still on the site ({len(stale_prices)}), see PRICING.md:")
    for d in stale_prices[:12]:
        fails.append(f"    {d}")
    if len(stale_prices) > 12:
        fails.append(f"    ...and {len(stale_prices) - 12} more")

# --- FAQ prices: the schema answer can't quote a price the page doesn't -------
# Most pages carry each FAQ answer twice, visible and in the FAQPage JSON-LD.
# Every dollar amount in a schema answer has to appear in the page's visible
# text (the questions are often worded differently, so this doesn't pair them
# up), or Google is reading a price the customer never sees.
import html as _html
for p in pages:
    rel = str(p.relative_to(ROOT))
    src = p.read_text(encoding="utf-8")
    blocks = JSONLD.findall(src)
    try:
        g = json.loads(blocks[0]).get("@graph", []) if blocks else []
    except json.JSONDecodeError:
        continue
    text = re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", JSONLD.sub("", src))))
    for node in g:
        if node.get("@type") != "FAQPage":
            continue
        for q in node.get("mainEntity", []):
            ans = q.get("acceptedAnswer", {}).get("text", "")
            for amt in sorted(set(re.findall(r"\$\d[\d,]*\d|\$\d", ans))):
                if not re.search(re.escape(amt) + r"(?![\d,]*\d)", text):
                    fails.append(f"{rel}: FAQ schema says {amt} for \"{q.get('name','')[:50]}\" but the page never shows it")

# --- review count: the raw HTML has to match site-stats.js ---------------------
# site-stats.js fixes the count in the browser, but AI crawlers read the raw
# HTML, so every hard-coded count has to be bumped with it. It drifted once:
# site-stats.js went to 41 and 35 pages stayed at 40.
m = re.search(r"reviewCount:\s*(\d+)", (ROOT / "site-stats.js").read_text(encoding="utf-8"))
if not m:
    fails.append("site-stats.js: no reviewCount")
else:
    n = m.group(1)
    REV = re.compile(r'"reviewCount": "(\d+)"|\b(\d{2,3})\+?(?:</strong>|</span>|</div>)?\s*(?:five-star\s+|Google\s+)*reviews?\b'
                     r'|across (\d{2,3}) (?:Google )?reviews'
                     r'|data-md-reviews="[^"]*">(\d+)|stat-num">(\d+)\+?</(?:div|span)>\s*<div class="stat-label">Reviews',
                     re.I)
    off = []
    for q in price_files:
        if not q.exists():
            continue
        for lineno, line in enumerate(q.read_text(encoding="utf-8").splitlines(), 1):
            for hit in REV.finditer(line):
                got = next(g for g in hit.groups() if g)
                if got != n:
                    off.append(f"{q.relative_to(ROOT)}:{lineno}: {got}  {line.strip()[:70]}")
    if off:
        fails.append(f"review count differs from site-stats.js ({n}) in {len(off)} place(s):")
        for d in off[:12]:
            fails.append(f"    {d}")

# --- every quote is a real review, word for word ------------------------------
# CLAUDE.md "Reviews and testimonials". On 2026-11-03 five service pages had a
# "Real Review" box with an invented customer ("Mark R.", "near Cavalero Hill")
# and the print pieces had words added to Angela's. So every testimonial box,
# blockquote and JSON-LD reviewBody on a served page has to appear, word for
# word (case and punctuation aside), in one of the reviews on /reviews/, which
# is the copy of the Google profile. A quote waiting on Mikey goes in PENDING
# with why; take it out when he answers.
# 2026-11-07: class="review" added. The ceramic coating page had two invented
# customers ("Daily Driver, Lake Stevens", "SUV Owner, Monroe") in div.review
# boxes, which the list above didn't look at.
PENDING = {
}
# Real customers' words that aren't on Google. Mikey, 2026-11-29: "Matt K." is a
# real customer who told him this directly; it isn't one of the Google reviews.
# So it shows as "Matt K., a customer": never under a Google label, never with
# stars (stars say someone rated him somewhere), never as a JSON-LD reviewBody
# (that's the review data next to the Google rating), and in one wording only
# (pages had two, one with an "and" added).
NOT_GOOGLE = {
    "mikey showed up on time did exactly what he said charged exactly what he quoted that kind of service is really rare these days": "Matt K.",
}
def _qnorm(t):
    t = _html.unescape(t).lower().replace("\u2019", "'")
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()
_rv = (ROOT / "reviews/index.html").read_text(encoding="utf-8")
_real = [_qnorm(re.sub(r"<[^>]+>", " ", m.group(1)))
         for m in re.finditer(r'<div class="rv-text">(.*?)</div>', _rv, re.S)]
if len(_real) < 30:
    fails.append(f"/reviews/: only {len(_real)} reviews found, the quote check can't trust it")
_unreal = []
for q in served:
    if not q.exists() or q.suffix != ".html" or q == ROOT / "reviews/index.html":
        continue
    txt = q.read_text(encoding="utf-8")
    found = [json.loads('"' + m.group(1) + '"') for m in re.finditer(r'"reviewBody":\s*"((?:[^"\\]|\\.)*)"', txt)]
    found += [re.sub(r"<[^>]+>", "", m.group(1)) for m in re.finditer(
        r'class="(?:(?:testimonial|review-card|t-quote|quote)[^"]*|review(?:\s[^"]*)?)"[^>]*>\s*(?:<[^>]+>[^<a-zA-Z]*)*?<p>(.*?)</p>', txt, re.S)]
    found += [re.sub(r"<[^>]+>", " ", m.group(1)) for m in re.finditer(r"<blockquote[^>]*>(.*?)</blockquote>", txt, re.S)]
    for f in found:
        n = _qnorm(f)
        if len(n) < 15 or any(n.startswith(k) for k in PENDING) or n in NOT_GOOGLE:
            continue
        if not any(n in r for r in _real):
            _unreal.append(f"{q.relative_to(ROOT)}: {f.strip()[:70]}")
    for m in re.finditer(r'"reviewBody":\s*"((?:[^"\\]|\\.)*)"', txt):
        if _qnorm(json.loads('"' + m.group(1) + '"')) in NOT_GOOGLE:
            _unreal.append(f"{q.relative_to(ROOT)}: a customer quote that isn't on Google is in the review data: {m.group(1)[:50]}")
    for k, who in NOT_GOOGLE.items():
        for m in re.finditer(re.escape(who), txt):
            tail = txt[m.start():m.start() + 120]
            if "★" in tail or "Google" in tail:
                _unreal.append(f"{q.relative_to(ROOT)}: {who} is a customer, not a Google review: no stars or Google label by the name")
if _unreal:
    fails.append(f"quote that isn't a Google review word for word ({len(_unreal)}), see CLAUDE.md Reviews:")
    fails += [f"    {u}" for u in _unreal[:10]]

# --- the schema generator reproduces every page ------------------------------
# tools/build-entity-graph.py writes each page's JSON-LD from the page itself
# (title, meta description, FAQ, breadcrumb) and its own tables (the business
# node, the twelve towns, each page's Service). If a rerun would change a page,
# the two have drifted apart: on 2026-10-05 a rerun would have dropped four
# towns from areaServed on every page and put Duvall back in Snohomish County,
# and 15 pages had a meta description edited without its JSON-LD copy. Fix the
# page or the generator's tables, then `python3 tools/build-entity-graph.py --apply`.
# Since 2026-10-07 that includes the FAQ: the FAQPage schema is built from the
# questions the page shows, so a visible answer edited without a rerun fails
# here, and so does a schema question with no visible twin.
import importlib.util
sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("entity_graph", ROOT / "tools" / "build-entity-graph.py")
eg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eg)
regen = []
for p in pages:
    rel = str(p.relative_to(ROOT))
    src = p.read_text(encoding="utf-8")
    new, _ = eg.rebuild(rel, src)
    if new is not None and new != src:
        regen.append(rel)
if regen:
    fails.append(f"a rerun of tools/build-entity-graph.py would change {len(regen)} page(s), "
                 f"so its tables (or a page's visible FAQ) and the schema disagree: {regen[:8]}")

# --- sitemap.xml dates -------------------------------------------------------
# A page's <lastmod> can't be older than the page. On 2026-10-07 31 of 43 still
# said 2026-08-01 after the 10-05 fact audit, and the search engines' stale
# copies were feeding AI answers prices the site had retired. Pages it can't
# date (older than a shallow clone) are skipped, not guessed.
# Fix: `python3 tools/sitemap-lastmod.py --apply`.
_spec = importlib.util.spec_from_file_location("sitemap_lastmod", ROOT / "tools" / "sitemap-lastmod.py")
sl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sl)
stale = [f"/{p} says {cur}, changed {want}" for p, (cur, want) in
         sl.expected((ROOT / "sitemap.xml").read_text(encoding="utf-8")).items() if want and cur < want]
if stale:
    fails.append(f"sitemap.xml lastmod older than the page ({len(stale)}), run tools/sitemap-lastmod.py --apply:")
    fails.extend(f"    {d}" for d in stale[:12])
# The served towns live in three places: TOWNS on the homepage (the map and the
# ZIP checker), CITIES in the generator (areaServed on every page), and a city
# page for each one that has p: set. They have to name the same twelve.
yes = re.findall(r"\{\s*n:'([^']+)',\s*t:'yes'", home)
if set(yes) != set(eg.CITIES):
    fails.append(f"served towns disagree: TOWNS has {sorted(set(yes) - set(eg.CITIES))} that CITIES "
                 f"in build-entity-graph.py doesn't, CITIES has {sorted(set(eg.CITIES) - set(yes))} that TOWNS doesn't")
for bad in ("Lynnwood", "Edmonds"):
    if bad in eg.CITIES or bad in yes:
        fails.append(f"{bad} is listed as served; Mikey said no (CLAUDE.md, the service area)")

# --- the facts table, in the copy --------------------------------------------
# What the 2026-10-05 audit found by reading, written down so it fails next time
# instead of waiting for the next audit. Each rule is a fact from CLAUDE.md.
def copy_text(src):
    """What a reader or a crawler gets: visible text, meta content, alt text and
    JSON-LD, without CSS, SVG or the page's own JavaScript."""
    attrs = " . ".join(re.findall(r'<meta [^>]*content="([^"]*)"', src) + re.findall(r'\balt="([^"]*)"', src))
    s = re.sub(r"<(style|svg|noscript)\b.*?</\1>", " ", src, flags=re.S | re.I)
    s = re.sub(r"<script(?![^>]*ld\+json)\b.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"<(?:/p|/li|/h\d|/td|/tr|br|/div)\b[^>]*>", " . ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", _html.unescape(s + " . " + attrs))

SENT = re.compile(r"(?<=[.!?])[\"”']?,?\s+|\s\.\s")
copies = {str(p.relative_to(ROOT)): copy_text(p.read_text(encoding="utf-8")) for p in pages}
copies["llms.txt"] = (ROOT / "llms.txt").read_text(encoding="utf-8")

# Durations. A range's subject is the last of these named before it in the
# sentence (or the first after it): full detail 3-5 h, never 3-4; a basic
# interior about 90 minutes, 2-4 h with extraction or pet hair; one-step
# correction 6-8 h (multi-stage is counted in days). Exterior, coating and
# pet hair on its own have no number in the facts table, so they aren't checked.
# An exterior is about 1-2 h (CLAUDE.md, 2026-10-05).
HOURS = re.compile(r"(\d+(?:\.\d+)?)\s*(?:–|-|to)\s*(\d+(?:\.\d+)?)\s*(?:hours?|hrs?)\b", re.I)
SUBJ = re.compile(r"full details?|interior (?:and|\+|&) exterior|\binteriors?\b|\bexteriors?\b|correction|coating|pet hair|\bwash\b", re.I)
ALLOWED = {"full detail": {("3", "5")}, "interior": {("2", "4")}, "correction": {("6", "8")},
           "exterior": {("1", "2")}}   # exterior: set 2026-10-05 to fit the calendar's 2 hr plan
wrong_time = []
for rel, text in copies.items():
    for sent in SENT.split(text):
        for h in HOURS.finditer(sent):
            before = list(SUBJ.finditer(sent, 0, h.start()))
            after = SUBJ.search(sent, h.end())
            if after and after.start() - h.end() > 30:
                after = None   # "2-5 hours of hands-on work ... covering interior stains" isn't about an interior
            m = before[-1] if before else after
            if not m:
                continue
            subj = m.group(0).lower().rstrip("s")
            subj = "full detail" if subj.startswith(("full detail", "interior and", "interior +", "interior &")) else subj
            if subj in ALLOWED and (h.group(1), h.group(2)) not in ALLOWED[subj]:
                wrong_time.append(f"{rel}: {subj} {h.group(0)!r} in \"{sent.strip()[:90]}\"")
if wrong_time:
    fails.append(f"a duration that isn't the facts table's ({len(wrong_time)}):")
    fails.extend(f"    {w}" for w in wrong_time[:12])

# The quote calculator takes 60 seconds, never 30 or 90.
for rel, text in copies.items():
    for m in re.finditer(r"\b(30|90)[- ]second", text):
        fails.append(f"{rel}: \"{m.group(0)}\", the quote takes 60 seconds")

# Claims retired or never true, in the pages and in everything that prints or
# posts the facts. Lines that define a generator's own ban list are skipped.
RETIRED_CLAIMS = [
    (re.compile(r"cars? (?:a|per) week|limited spots|a few (?:a|per) week|\d+-spot cap|spots? left", re.I),
     "a scarcity claim: the one scarcity line is the live next opening"),
    (re.compile(r"onsite in \d+\s*-\s*\d+\s*hrs", re.I),
     "a turnaround his week can't keep (one weekday job, Saturdays, never same day)"),
    (re.compile(r"every 1 ?(?:to|-|–|&ndash;) ?3 months|frequency tiers|\d+-\d+ a year \(clean club", re.I),
     "a Clean Club schedule: it's every 4 or 8 weeks"),
    # 2026-10-07: "mobile detailing is 2-5 hours" sat on two pages. No job is:
    # exterior 1-2, interior about 90 minutes (2-4 with extraction), full 3-5.
    (re.compile(r"\b2 ?(?:-|–|&ndash;|to) ?5 (?:hours|hrs)\b", re.I),
     "a duration no job has: exterior 1-2 hours, interior about 90 minutes (2-4 with extraction), full 3-5"),
    (re.compile(r"(?=.*\b(?:club|member|recurring)).*?\b(bi-monthly|quarterly)\b", re.I),
     "a Clean Club schedule: it's every 4 or 8 weeks"),
    # 2026-10-18: nine footers, three CTAs, the homepage hero and the ceramic
    # meta promised the whole county. Lynnwood and Edmonds are in it and he
    # said no to both; the area is the twelve towns.
    (re.compile(r"(?:anywhere in|all of) Snohomish County|most of the county|whole county", re.I),
     "wider than the twelve towns he serves (Lynnwood and Edmonds are in the county and he doesn't go)"),
    # 2026-11-03: the homepage said he's in all twelve towns "every week" (the
    # facts table says most weeks; his week holds about 7 jobs), and the city
    # service template carried tallies nobody kept: "most ... jobs start here",
    # "dozens of ... HOAs", "one of my busiest zip codes", "pays for itself".
    (re.compile(r"(?:Arlington|towns?|I'?m in|I am|Mikey is in) every week", re.I),
     "more than the facts table: he's in the twelve towns most weeks"),
    (re.compile(r"jobs start here|dozens of [\w ]{0,20}(?:HOAs|customers|clients|jobs)|busiest zip|most of my [\w ]{0,20}(?:clients|customers|members)|pays for itself", re.I),
     "a tally or payoff nobody kept: say what happens, not how often it happens to him"),
]
claim_files = price_files + [ROOT / "outreach/DIRECTORIES.md", ROOT / "outreach/CALL-SCRIPT.md",
                             ROOT / "print/tools/build-business-card.cjs", ROOT / "print/tools/build-yard-sign.cjs",
                             ROOT / "print/tools/build-air-freshener.cjs", ROOT / "print/tools/build-car-decal.cjs",
                             ROOT / "print/tools/build-gift-card.cjs", ROOT / "print/tools/build-shared-postcard.cjs"]
for q in claim_files:
    if not q.exists():
        continue
    for lineno, line in enumerate(q.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"\[/.*/i?,\s*'", line):
            continue
        for rx, why in RETIRED_CLAIMS:
            m = rx.search(line)
            if m:
                fails.append(f"{q.relative_to(ROOT)}:{lineno}: \"{m.group(m.lastindex or 0)}\" is {why}")

# Payment is after the work, never a deposit. A sentence about a deposit has to
# say no to it (questions are fine: "Is a deposit required?").
for rel, text in copies.items():
    for sent in SENT.split(text):
        if re.search(r"deposit", sent, re.I) and not sent.rstrip().endswith("?") \
                and not re.search(r"\b(no|never|not|don't|do not|without|zero|nothing)\b|\$0", sent, re.I):
            fails.append(f"{rel}: deposit without a no: \"{sent.strip()[:90]}\"")

# Voice: one guy, "I". The descriptions are what Google and share cards show,
# where "we" never means "you and me". On the page, only the business "we".
# Legal pages are written in "we" on purpose; reviews are customers talking.
LEGAL_PAGES = ("privacy-policy/", "terms/", "sms-opt-in/")
NOT_MIKEY = LEGAL_PAGES + ("reviews/",)
for p in pages:
    rel = str(p.relative_to(ROOT))
    src = p.read_text(encoding="utf-8")
    descs = re.findall(r'<meta (?:name|property)="(?:description|og:description|twitter:description)" content="([^"]*)"', src)
    descs += re.findall(r'"description": "((?:[^"\\]|\\.)*)"', src)
    for d in descs if not rel.startswith(LEGAL_PAGES) else []:
        m = re.search(r"\b(we|we're|we’re|we'll|our)\b", d, re.I)
        if m:
            fails.append(f"{rel}: \"{m.group(0)}\" in a description, it's one guy: \"{d[:70]}\"")
    if rel.startswith(NOT_MIKEY):
        continue
    text = copies[rel]
    for m in re.finditer(r"\bwe(?: come| bring| detail| offer| serve| service| extract| work in| send| don't just| don’t just)\b"
                         r"|\bour (?:team|crew|detailers|services)\b|\bOur Services\b", text, re.I):
        fails.append(f"{rel}: business \"{m.group(0)}\", it's \"I\"")
    for m in re.finditer(r"\b(seamless\w*|elevat(?:e|es|ed|ing)|unlock\w*|transform(?:s|ed|ing|ative|ation)?|jaw[- ]dropping"
                         r"|meticulous\w*|showroom[- ](?:shine|clean|finish|ready|quality)|bumper[- ]to[- ]bumper perfection)\b|\b(?:it'?s|is|isn['’]t) not just\b|\bnot just\b",
                         text, re.I):
        fails.append(f"{rel}: agency word \"{m.group(0)}\"")
    # "Book Your" too: the phone QA (2026-10-06) found five footers saying
    # "Book Your Detail Today" that the "Get Your" check let through.
    for m in re.finditer(r"<(?:a|button)\b[^>]*>\s*((?:Get|Book) Your[^<]{0,30})", src):
        fails.append(f"{rel}: button says \"{m.group(1).strip()}\", buttons say \"Get My\" / \"Book My\"")

# --- what Google's scaled-content and accuracy rules punish (2026-11-29) -------
# Mikey sent a video about sites wiped out by unreviewed AI pages. Two things
# here were that: seven city-service pages that were 53 to 73% the same text
# once the town name was swapped (folded into the service pages that day), and
# lines nobody checked against the facts: "All of Snohomish County" (Lynnwood
# and Edmonds are in it and he said no), "better availability, faster
# response" for one town (every town books from the same calendar), "most
# clients ..." (a tally nobody kept), a text invoice link (it's cash, check,
# Venmo or Zelle), polishing sold as the fix for rock chips (the scratches post
# says chips are touch-up paint), and the "X cars catch hell ... working
# overtime" template. A tag in the middle ("All of <span>Snohomish County")
# hid the first from the line check above, so these read the copy, not the HTML.
_tmpl_towns = ["lake stevens", "mill creek", "granite falls", "snohomish", "everett", "monroe",
               "marysville", "bothell", "duvall", "mukilteo", "woodinville", "arlington"]
def _shingles(src):
    s_ = re.sub(r"<head\b.*?</head>", " ", src, flags=re.S | re.I)
    s_ = re.sub(r"<(script|style|svg|noscript|nav|footer|header|template)\b.*?</\1>", " ", s_, flags=re.S | re.I)
    s_ = _html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->", " ", s_, flags=re.S))).lower()
    for t_ in _tmpl_towns:
        s_ = s_.replace(t_, " town ")
    w_ = re.findall(r"[a-z0-9$']+", s_)
    return {tuple(w_[i:i + 8]) for i in range(len(w_) - 7)}
# A page more than half the same 8-word runs as another (after swapping town
# names) is a near copy. City pages share their FAQ, steps and quote box and
# land at 27 to 47%; the seven folded pages were 53 to 73%. Make the page say
# something only true of it, or fold it into the other.
_sh = {}
for p in pages:
    src = p.read_text(encoding="utf-8")
    if re.search(r'<meta name="robots" content="[^"]*noindex', src) or 'http-equiv="refresh"' in src:
        continue
    _sh[str(p.relative_to(ROOT))] = _shingles(src)
_names = sorted(_sh)
for i_, a_ in enumerate(_names):
    for b_ in _names[i_ + 1:]:
        A_, B_ = _sh[a_], _sh[b_]
        if A_ and B_ and len(A_ & B_) / min(len(A_), len(B_)) > 0.50:
            fails.append(f"{a_} and {b_} are {len(A_ & B_) / min(len(A_), len(B_)):.0%} the same text "
                         f"(town names swapped): a near copy is what Google files as scaled content")
UNBACKED = [
    (re.compile(r"all of snohomish county|snohomish county, all of it|anywhere in (?:the|snohomish) county|"
                r"if you'?re in the county|whole county|most of the county", re.I),
     "wider than the twelve towns (Lynnwood and Edmonds are in the county and he said no)"),
    (re.compile(r"better availability|faster (?:response|scheduling)|fastest availability|same-week availability", re.I),
     "an availability promise: every town books from the same calendar"),
    (re.compile(r"\bmost (?:clients|customers)\b", re.I),
     "a tally nobody kept: say what happens, not how often"),
    (re.compile(r"invoice link|card link|pay (?:by|with) card", re.I),
     "a payment he doesn't take: cash, check, Venmo or Zelle"),
    (re.compile(r"gravel chip work|chip (?:repair|removal)|(?:remove|fix|polish out)s? (?:rock |stone )?chips(?!\?)", re.I),
     "polishing sold as a chip fix: a chip is touch-up paint (see the scratches post)"),
    (re.compile(r"catch(?:es)? hell|working overtime|constantly under attack|factory[- ]fresh|dealer[- ]fresh|trifecta", re.I),
     "template copy that reads as machine-written"),
    (re.compile(r"[a-z,] - [a-z]"),
     "a spaced hyphen used as a dash: same rule as the em dash"),
    # 2026-11-30, the second pass: five town pages each said trucks were "most
    # of what I do", Mill Creek promised a "low-profile truck" and near-me "same
    # truck" (his car is a 2005 Accord), near-me said "I work Wednesday through
    # Saturday" (he works Tuesday to Saturday, and copy never names the days),
    # 17 pages said "5+ years" (the fact is detailing since 2021), Duvall said
    # "nobody else does it consistently", and three pages closed on "If it got
    # dirty in Snohomish County, I've cleaned it."
    (re.compile(r"most of what i (?:do|detail)\b|seen (?:it |them )?\d+ times", re.I),
     "a tally nobody kept: say what happens, not how often"),
    (re.compile(r"(?:same|low-profile|my work) (?:truck|van)\b|my (?:van|trailer)\b", re.I),
     "a vehicle he doesn't have: his car is a 2005 Accord (print/car-decal/README.md)"),
    (re.compile(r"\bI work (?:mon|tues|wednes|thurs|fri|satur|sun)days?\b|today'?s schedule", re.I),
     "a schedule claim: copy says weekday afternoons and Saturdays, never same day"),
    (re.compile(r"\b\d+\+ years\b|\byears exp\b|\b\d+ years of experience\b", re.I),
     "a count of years: the fact is detailing since 2021"),
    (re.compile(r"nobody else (?:does|do|comes)|there aren.t (?:many|a lot of) detail shops|if it got (?:dirty|muddy|scratched) in", re.I),
     "template copy that reads as machine-written"),
    # 2026-12-09, the third pass (Mikey: "go through everything"): "photos sent
    # when I'm done" and "before/after every job" on ten pages (he didn't
    # confirm it), "usually five minutes from your driveway" (Arlington and
    # Bothell are half an hour), "out of my own rig" (his car is a 2005 Accord),
    # "until you're grinning" / "makes you smile" (narrating the customer),
    # eleven "tell me which days suit you and I'll send you the next openings"
    # (the calculator shows the openings), an "engine bay" add-on that isn't in
    # the price book, and an Exterior with a clay bar and wax (it's a spray
    # sealant; ceramic wax is a $20 extra, Mikey 2026-12-09).
    (re.compile(r"photos sent when|before/after every (?:time|job)|text you photos", re.I),
     "a promise Mikey didn't confirm: he texts when he's done, not photos every time"),
    (re.compile(r"usually five minutes from your driveway|my own rig|mobile (?:detailing )?rig\b|my rig\b", re.I),
     "not backed: he's based in Snohomish (Arlington and Bothell are half an hour) and drives a 2005 Accord"),
    (re.compile(r"you'?re grinning|makes you smile", re.I),
     "narrating the customer's emotions: say what happens in the driveway"),
    (re.compile(r"send you the next openings|really flexible", re.I),
     "stale booking copy: the quote tool shows his real openings, weekday afternoons and Saturdays"),
    (re.compile(r"engine bay", re.I),
     "an add-on that isn't in the price book or the calculator"),
    # The call page's Exterior slipped past the next rule until 2026-12-21, when
    # Mikey said clay isn't in an Exterior. It's prep on correction and coating.
    (re.compile(r"hand wash, (?:decontamination, )?clay|professional clay bars", re.I),
     "clay on an Exterior or Full Detail: it isn't included (Mikey, 2026-12-21)"),
    (re.compile(r"clay bar,? (?:and )?(?:wax|treatment)|clay bar, wax or sealant|upholstery shampoo|shampoo on fabric", re.I),
     "more than the price book includes: Exterior is a spray sealant, carpet shampoo is a $20 extra"),
]
for rel, text in copies.items():
    if rel.startswith(NOT_MIKEY):
        continue
    for rx_, why_ in UNBACKED:
        m_ = rx_.search(text)
        if m_:
            fails.append(f"{rel}: \"{text[max(0, m_.start() - 30):m_.end() + 30].strip()}\" is {why_}")

# 2026-12-21, the copy rewrite (Mikey: the pages read "too AI unnatural"). The
# homepage was left out of that job, so it's skipped here until he says to
# change it, and /reviews/ is customers' own words.
REWRITE = [
    (re.compile(r"\bno crew\b|subcontractor|rotating (?:crew|staff)|\bjust me\b|\bone-(?:man|person)\b|same hands|start to finish by me", re.I),
     "more than Mikey claims: say \"I detail every car\" and stop there"),
    (re.compile(r"\b0 refunds|ever asked for a refund", re.I),
     "a refund tally that isn't backed: say what the guarantee does"),
    (re.compile(r"regular week|(?:in|there|them|Arlington) most weeks", re.I),
     "template copy: say \"I come to you in <town>\""),
    # The eleven town pages, rewritten 2026-12-21.
    (re.compile(r"booked in under|hand over a dollar|core service (?:area|cit)|earn their dirt|ready for a reset", re.I),
     "template copy that came off the town pages: say what happens"),
    (re.compile(r"\bi drive an? \w+|in a (?:regular )?pickup, not|passenger-vehicle setup", re.I),
     "what Mikey drives: he doesn't want it on a page (2026-12-21)"),
]
# (/qqc-embed/ is the homepage's calculator, copied, so it's skipped with it.)
for rel, text in copies.items():
    if rel in ("index.html", "qqc-embed/index.html", "reviews/index.html") or rel.startswith(NOT_MIKEY):
        continue
    for rx_, why_ in REWRITE:
        m_ = rx_.search(text)
        if m_:
            fails.append(f"{rel}: \"{text[max(0, m_.start() - 30):m_.end() + 30].strip()}\" is {why_}")

# Meta descriptions over 155 characters get cut by Google.
for p in pages:
    m = re.search(r'<meta name="description" content="([^"]*)"', p.read_text(encoding="utf-8"))
    if m and len(_html.unescape(m.group(1))) > 155:
        fails.append(f"{p.relative_to(ROOT)}: meta description is {len(_html.unescape(m.group(1)))} characters, keep it under 155")

# City pages stay 900+ words of content (nav, header and footer don't count).
def words(src):
    s = re.sub(r"<head\b.*?</head>", " ", src, flags=re.S | re.I)
    s = re.sub(r"<(script|style|svg|noscript|template|nav|footer|header)\b.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9$][\w'’$.,/+-]*", _html.unescape(re.sub(r"<[^>]+>", " ", s))))
for town, path in re.findall(r"\{\s*n:'([^']+)',\s*t:'yes'[^}]*?p:'(/[^']+/)'", home):
    page = ROOT / path.strip("/") / "index.html"
    if page.exists() and words(page.read_text(encoding="utf-8")) < 900:
        fails.append(f"{page.relative_to(ROOT)}: {words(page.read_text(encoding='utf-8'))} words, city pages keep 900+")

# The guarantee goes in four places on the homepage: the hero, the price reveal
# in the calculator, the Love It Guarantee section and the final CTA. Outside
# that section, that's three.
outside = re.sub(r'<section class="grt4".*?</section>', " ", home, flags=re.S)
outside = re.sub(r"<(script|style|svg|noscript|head)\b.*?</\1>", " ", outside, flags=re.S | re.I)
outside = _html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->", " ", outside, flags=re.S)))
said = re.findall(r"pay (?:only )?(?:if|until|when) you(?:'re| are)? (?:love|happy)|love it or it'?s free|don'?t love it\?",
                  outside.replace("’", "'"), re.I)
if len(said) != 3:
    fails.append(f"index.html: the guarantee is said {len(said)} times outside the Love It Guarantee section; "
                 f"it belongs in the hero, the price reveal and the final CTA only")

# Every image is served from mikeysdetailing.com (GROWTH-PLAN.md SG5). Until
# 2026-10-05, 22 loaded from Google Drive, two of them 1.6 MB with a customer's
# plate readable. A Drive or i.ibb.co link breaks the day its owner tidies up.
for p in pages:
    src = p.read_text(encoding="utf-8")
    for m in re.finditer(r'<img\b[^>]*\ssrc="(https?://(?!mikeysdetailing\.com/)[^"]+)"'
                         r'|<meta property="og:image" content="(https?://(?!mikeysdetailing\.com/)[^"]+)"', src):
        fails.append(f"{p.relative_to(ROOT)}: image served from another site: {(m.group(1) or m.group(2))[:80]}")

# --- social profiles: one footer row, the same six everywhere ----------------
# Added 2026-10-14 (Mikey: footer links to his profiles). The row is pasted into
# every footer, so it drifts like everything else here; the #business sameAs in
# tools/build-entity-graph.py names the same six. Yelp went in 2026-10-14 once
# it showed (425) 600-7897. Only listings that show his right number and no
# street address go here (Yellow Pages and two Nextdoor copies don't, yet).
SOCIAL = ["https://g.page/r/CRCuKQ982VIZEBE",
          "https://www.yelp.com/biz/mikeys-mobile-detailing-snohomish-4",
          "https://www.facebook.com/1404175872772078",
          "https://www.instagram.com/mikeysdetailing_sno/",
          "https://www.youtube.com/@MikeysDetailing",
          "https://nextdoor.com/pages/mikeys-mobile-detailing-snohomish-snohomish-wa/"]
# Standalone ad landing pages carry their own brand and no exit links, so they
# skip the "Find me on" row (Mikey, 2026-12-08, the headlight page). The truth
# checks (reviews word for word, prices, claims, em dashes) still read them.
STANDALONE = {"headlights"}
for p in pages:
    if p.relative_to(ROOT).parts[0] in STANDALONE:
        continue
    src = p.read_text(encoding="utf-8")
    foot = re.search(r"<footer\b.*?</footer>", src, re.S)
    if not foot:
        continue
    row = re.search(r'<p class="footer-social".*?</p>', foot.group(0), re.S)
    got = re.findall(r'href="([^"]+)"', row.group(0)) if row else []
    if got != SOCIAL:
        fails.append(f"{p.relative_to(ROOT)}: footer \"Find me on\" row is missing or differs from SOCIAL")
    for m in JSONLD.finditer(src):
        for node in json.loads(m.group(1)).get("@graph", []):
            if node.get("@id") == "https://mikeysdetailing.com/#business" and node.get("sameAs") != SOCIAL:
                fails.append(f"{p.relative_to(ROOT)}: #business sameAs differs from SOCIAL")

# --- one site header ------------------------------------------------------------
# Added 2026-11-07 (Mikey: one header on every page). 44 pages carry a copy of
# tools/site-header/header.html, written by tools/site-header.py; the homepage,
# About, Reviews, Maintenance and the legal pages keep their own #mikeyHeader.
# A page with neither, or a copy that differs from the template, fails here.
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("site_header", ROOT / "tools" / "site-header.py")
site_header = _ilu.module_from_spec(_spec); _spec.loader.exec_module(site_header)
for p in pages:
    if p.relative_to(ROOT).parts[0] in site_header.SKIP_DIRS:
        continue
    src = p.read_text(encoding="utf-8")
    if 'id="mikeyHeader"' in src and site_header.START not in src:
        continue
    want = site_header.expected(src)
    if want is None:
        if re.search(r'<meta name="robots" content="[^"]*noindex', src) or "http-equiv=\"refresh\"" in src:
            continue
        fails.append(f"{p.relative_to(ROOT)}: no site header (neither #mikeyHeader nor tools/site-header.py's block)")
    elif want != src:
        fails.append(f"{p.relative_to(ROOT)}: site header differs from tools/site-header/header.html, run tools/site-header.py --apply")

# --- payment methods ------------------------------------------------------------
# Added 2026-11-07: the homepage FAQ said "I take cash, card, and the usual apps"
# after the facts table had been corrected to cash, check, Venmo or Zelle, no
# cards (checked 2026-11-03 against his texts and the dashboard).
for p in pages:
    for m_ in re.finditer(r"(?i)\b(?:cash,? (?:credit )?cards?\b|take (?:credit )?cards\b(?! ?\?)|apple pay|cash, card)", p.read_text(encoding="utf-8")):
        fails.append(f"{p.relative_to(ROOT)}: says he takes cards ({m_.group(0)!r}); it's cash, check, Venmo or Zelle")
        break

# --- links into the homepage land on something ---------------------------------
# Added 2026-11-07: nine "/#contact" links (the ceramic page's two Get My Quote
# buttons among them) and three each of "/#guarantee" and "/#faq" pointed at
# ids the homepage doesn't have, so they dropped people at the top of it.
# 2026-12-22: "/#services" is an id, but it's a hidden step inside the calculator,
# so it dropped people at the top too. Ids in the calculator card don't count.
_home = (ROOT / "index.html").read_text(encoding="utf-8")
_card = _home[_home.index('id="qqcCard"') + len('id="qqcCard"'):_home.index("<!-- /qqc-card-col -->")]
_home_ids = set(re.findall(r'\bid="([^"]+)"', _home.replace(_card, "")))
for p in pages:
    for a_ in sorted(set(re.findall(r'href="/#([^"]+)"', p.read_text(encoding="utf-8")))):
        if a_ not in _home_ids:
            fails.append(f"{p.relative_to(ROOT)}: links to /#{a_}, which isn't a section on the homepage")

# --- the embedded quote calculator ------------------------------------------------
# Added 2026-12-21: /qqc-embed/ is made from the homepage's calculator, and the
# "What are you driving?" starter from one template. A calculator change that
# isn't rerun would leave a town page quoting a different price than the homepage.
_spec = _ilu.spec_from_file_location("qqc_embed", ROOT / "tools" / "qqc-embed.py")
qqc_embed = _ilu.module_from_spec(_spec); _spec.loader.exec_module(qqc_embed)
for p, want in qqc_embed.wanted().items():
    if not p.exists() or p.read_text(encoding="utf-8") != want:
        fails.append(f"{p.relative_to(ROOT)}: quote calculator embed is out of date, run tools/qqc-embed.py --apply")

# --- report -----------------------------------------------------------------
print("=" * 72)
if fails:
    print(f"FAIL — {len(fails)} problem(s):")
    for f in fails: print("  ✗", f)
else:
    print("PASS — no problems")
if warns:
    print(f"\n{len(warns)} warning(s):")
    for w in warns: print("  !", w)
print("=" * 72)
print(f"{len(pages)} pages checked · {len(biz_fingerprints)} distinct #business node(s) · "
      f"{len(hrefs)} internal link targets")
sys.exit(1 if fails else 0)
