# Blog drafts

Posts written ahead so the blog keeps to about one a week (CLAUDE.md, "The
blog"). `drafts/` is excluded in `_config.yml` and skipped by
`tools/check-site.py`, so nothing here is served or checked until it moves
into `blog/`. Each was checked clean (facts, voice, em dashes, schema) on
2026-11-03 while sitting in `blog/`, then moved here. The December two were
written and checked the same way the same night; their meta line says
"December 2026" already.

**Re-checked 2026-12-21** against the facts table, `PRICING.md` and the live
pages, and corrected (condition pricing, headlights, what the exterior ends
with, a coating's 24 dry hours, Teresa H.'s review).

Each one only says what the site already says Mikey does. Re-read it against
the facts table before publishing: a price or a fact may have changed since.

**Mikey reads each one before it goes live** (2026-11-29). Mikey sent a video
about a site that never recovered from a Google penalty after publishing
one-shot AI posts; the fix it gives is a person reviewing every post and adding
their own experience. So the dates below are the earliest a post can go up, not
a schedule: each waits until he has read it, said yes, and answered its
questions. His answer goes into the post in his own words, a sentence or two
where the post already talks about that, and never gets dressed up.

## The order

| Earliest | Post | Feeds | Why now |
|---|---|---|---|
| Mon Nov 24 | `detailing-a-car-before-selling-it` (queue #5) | `/services/` (Full Detail) | Marissa J.'s review; no promised dollar figure |
| Mon Dec 1 | `how-to-get-vomit-smell-out-of-car` (queue #4) | `/services/interior.html` | Teresa H.'s review; high-intent search; no new price |
| Mon Dec 8 | `wax-vs-sealant-vs-ceramic-coating` (queue #10) | ceramic page | rainy season; only the ceramic page's own tiers and years; read the ceramic page's Search Console numbers before adding the link back |

## Publishing one (about two minutes, once Mikey has said yes)

Replace `SLUG` with the folder name, then:

0. Mikey has read it and said yes, and his answers to its questions are in
   it, in his words. If he hasn't, stop here and send him the questions.
1. `git mv drafts/blog/SLUG blog/SLUG`
2. In `blog/SLUG/index.html`, set `datePublished` and `dateModified` to the
   day it goes live (they say 2026-11-03 from when they were built). If it
   goes live in a different month from the one under the headline, change that
   too. Its picture waits in `drafts/images/`: move it to
   `images/illustrations/` and add it under the answer box the way the other
   posts have it (no caption, not in the schema or `og:image`).
3. Add its line to the top of the list in `blog/index.html`, `llms.txt` (Blog
   section, top) and `sitemap.xml` (above the newest post). The lines are
   below.
4. Add the link back from the page it feeds (below).
5. `python3 tools/site-header.py --apply` (the drafts were written before the shared header, 2026-11-07),
   `python3 tools/build-entity-graph.py --apply`, then
   `python3 tools/sitemap-lastmod.py --apply`, then
   `python3 tools/check-site.py` until it says PASS.
6. Cross it off in section 6 of `reports/2026-10-27-seo-research.md`.
7. Merge, wait for it to serve, then `python3 tools/indexnow.py /blog/SLUG/ /blog/`.

The RV post went live 2026-11-10, how to pick a detailer 2026-11-16.

### detailing-a-car-before-selling-it

- `blog/index.html`: `<li><a href="/blog/detailing-a-car-before-selling-it/">Detailing a Car Before You Sell It</a><p>When it pays (private sale), when to skip it (trade-in), and what a buyer notices first.</p></li>`
- `llms.txt`: `- [Detailing a car before you sell it](https://mikeysdetailing.com/blog/detailing-a-car-before-selling-it/): worth it for a private sale, usually not for a trade-in, what buyers notice, Full Detail $369 to $449.`
- `sitemap.xml`: same shape as above.
- Link back: from the Full Detail part of `/services/`: `<a href="/blog/detailing-a-car-before-selling-it/">Selling the car? Read this first.</a>`
- Questions for Mikey: (1) When you've detailed a car someone was about to
  sell, what did you spend the most time on, and did they tell you how the
  sale went? (2) What's the one thing a seller should do themselves before you
  show up?

### how-to-get-vomit-smell-out-of-car

- `blog/index.html`: `<li><a href="/blog/how-to-get-vomit-smell-out-of-car/">How to Get Vomit Smell Out of a Car</a><p>The first hour, where it hides, and why the smell comes back on the first warm day.</p></li>`
- `llms.txt`: `- [How to get vomit smell out of a car](https://mikeysdetailing.com/blog/how-to-get-vomit-smell-out-of-car/): lift and blot, enzyme cleaner, dry it, where it hides, why it comes back (padding), hot water extraction; Interior Detail $249 to $329.`
- `sitemap.xml`: same shape as above.
- Link back: on `/services/interior.html`, wherever it talks about odor or extraction: `<a href="/blog/how-to-get-vomit-smell-out-of-car/">Someone got sick in the car? Start here.</a>` If that's a visible FAQ answer, step 5 rewrites the schema.
- Read before publishing: the car seat paragraph says most manuals say not to soak or use strong cleaners on harness straps. That's general advice, not a claim about one brand; keep it that way.
- Questions for Mikey: (1) What's the worst one you've done, and what actually
  got the smell out? (2) Has one ever come back after you did it, and what did
  you do then?

### wax-vs-sealant-vs-ceramic-coating

- `blog/index.html`: `<li><a href="/blog/wax-vs-sealant-vs-ceramic-coating/">Wax vs Sealant vs Ceramic Coating in Washington Rain</a><p>How long each one lasts here, what each costs, and which one is worth it for your car.</p></li>`
- `llms.txt`: `- [Wax vs sealant vs ceramic coating](https://mikeysdetailing.com/blog/wax-vs-sealant-vs-ceramic-coating/): wax shortest, sealant months, coating 2 to 7 years by tier; Exterior Detail $199 to $279 ends with a spray sealant (2 to 3 months); ceramic from $500.`
- `sitemap.xml`: same shape as above.
- Link back: in the ceramic page's "Why Coat a Car Here" section, after "One coating protects it for 2 to 7 years.": ` <a href="/blog/wax-vs-sealant-vs-ceramic-coating/" style="color:var(--red);">Wax, sealant or coating: which one I'd pick.</a>`
- Read before publishing: it restates the ceramic tiers (Standard $500 2 to 3 yr, Pro $850 3 to 5 yr, Elite $1,300 5 to 7 yr) and the exterior prices. If either changed, change it here.
- Questions for Mikey: (1) The site says a spray sealant goes on at the end of
  your Exterior Detail. Is that right, and why that one? (The call page still
  says "clay bar" and "wax or sealant", so ask which list is true.) (2) What do you put on your own
  car, and how long does it last on it?
