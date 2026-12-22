# Working on mikeysdetailing.com

This is a static site: hand-written HTML per page, no build step, no framework.
Every page carries its own `<head>`, its own JSON-LD, and its own copy of the
nav, footer, quote calculator and FAQ. That's the thing to keep in mind before
you change any sentence — **there is almost certainly more than one copy of it.**

## The facts. Don't restate them from memory, and don't let them drift

These numbers appear on 30+ pages and in JSON-LD that Google reads separately
from the visible text. A customer reads one page and holds Mikey to it, so two
pages disagreeing is a promise he can't keep on one of them.

| Fact | The answer | Notes |
|---|---|---|
| Exterior detail | **$199–$279** | $199 sedan / $239 SUV-pickup / $279 van-3-row |
| Interior detail | **$249–$329** | $249 / $289 / $329 |
| Full detail | **$369–$449** | $369 / $409 / $449 |
| Size step | **+$40 SUV or pickup, +$80 van or 3-row** | condition (+$30 / +$60) and add-ons ride on top, outside the ranges |
| Ceramic coating | **from $500** | tiered, quoted |
| Clean Club | **$125 a visit** | members' price is locked in; kept at $125 on 2026-09-27 |
| Clean Club join | **$270 off the first Full Detail ($99 sedan / $139 SUV-pickup / $179 van-3-row); keep the next 3 club visits or pay back $90 each** | Mikey, 2026-10-04 (it launched 2026-10-03 at $150 off, keep 2, $75 each; those members keep their deal). Condition rides on top. Every 4 or 8 weeks at $125. Never more than $270 back, nothing owed before the first visit. Sold only on the call page (`/onbored/`), not on the public site |
| Paint correction | **from $400** | 1-Step $400+ / 2-Step $650+ / Multi-Stage $900+, quoted. One-step **6–8 hrs**, multi-stage **1–2 days** |
| Quote calculator takes | **60 seconds** | never 30, never 90 |
| Full detail takes | **3–5 hours** | never 3–4 |
| Basic interior takes | **about 90 minutes** | 2–4 hrs with extraction or pet hair |
| Exterior detail takes | **about 1–2 hours** | confirmed by Mikey, 2026-12-21 |
| What's in an exterior | **Hand wash and dry, wheels and tires, outside glass, door jambs, spray sealant. No clay bar** | Mikey, 2026-12-21: clay is not included. The call page and `outreach/DIRECTORIES.md` had said it was. Clay stays on the paint correction and ceramic pages, where it's prep Tire shine is **by request**, not on the checklist (whether it costs extra: ask). The $30 exterior polish is **by hand** |
| Rain | **He has a canopy** | Mikey, 2026-12-21. Copy never says he works through any rain: heavy rain means rescheduling, no fee |
| Clean Club visit takes | **unconfirmed** | Mikey wasn't sure (2026-10-05). Copy says a club visit takes less than a first detail, never a number |
| Cars detailed | **300+** | |
| Google rating | **5.0 across 44 reviews** | what the Business Profile API shows (44 on 2026-11-16: Bryan and Yanai K. on Nov 10 made it 42 written plus 2 star-only; 42 on 2026-11-10 with John P.; 41 on 2026-11-03 with Brittany H.; Muse read 40 on 2026-10-08). `site-stats.js` first, then every hard-coded copy; `check-site.py` finds them |
| Detailing since | **2021** | copy says "since 2021", never a count of years: "5+ years" sat on 17 pages until 2026-11-30, and it's only true if he started before December 2021 |
| Base / radius | **Snohomish, WA 98290**, ~25 miles | |
| Phone | **(425) 600-7897** | |
| When he works | **Tue–Fri one job at 1:00 PM; Sat 8:00 AM and 1:00 PM; never Sunday; Mondays off for now** | Saturday morning moved from 7:00 to 8:00 by Mikey on 2026-11-27 (his saved start times; the dashboard code default still says 7:00). Mikey, 2026-09-29, while he's in school until noon. Mondays off "for now" since 2026-10-10 (dashboard build `2026-10-10·no-mondays`); ask before bringing them back. Copy says "weekday afternoons and Saturdays", not exact times, because it'll change. The real times live in the dashboard (Bookings → Settings → My start times) |
| Longest job times | **Exterior 2 hrs, Interior 3 hrs, Full Detail 4.5 hrs** | the booking calendar plans on these; not customer copy (customers get the ranges above) |
| Google Ads area | **Snohomish, Monroe, Lake Stevens, Everett, Duvall, Bothell, Mill Creek** | Mikey, 2026-10-16, "for now": ads only within 30 min drive of his home (OSRM, centre of each town), then he added Bothell (34 min) and Mill Creek (36). Marysville and Granite Falls are 29 to 30 min and left out. City targets, presence only, never a radius around his address. Ads only: the site still serves all twelve. Ask before widening. `reports/2026-10-16-muse-ads-locations.md` |
| Capacity | **no weekly number** | "12 cars a week" was retired 2026-09-29 (his real week holds about 7). Scarcity is the live "Next opening" line instead |
| Payment | after the work, never a deposit. **Cash, check, Venmo or Zelle; no cards or Apple Pay** | a Clean Club card is saved with Stripe, not charged. Methods checked 2026-11-03 against his texts and the dashboard (no card link set); the site had said "Card, Apple Pay" |
| **Customer provides** | **outdoor water spigot + power outlet** | using theirs is how he keeps prices low. He can bring water and power if there's truly none, "if absolutely necessary" (Mikey, 2026-10-05): copy may say so as the exception, always with that reason, never as the default and never with a price |
| His car | **a 2005 Honda Accord** | `print/car-decal/README.md` (2026-10-05). Copy never gives him a truck, van or trailer: Mill Creek promised a "low-profile truck" and near-me "same truck" until 2026-11-30. **And never say he drives an Accord, or anything else about his car, on a page, post, ad or text** (Mikey, 2026-12-21) |
| Licensed / insured | **neither** | Mikey, 2026-10-05. Never claim or hint at either. `outreach/FLEET-EMAILS.md`: no dealership emails until he is |
| Old or wrong phone numbers | **(425) 232-1355**, **360-799-9312** and **(360) 797-5831** | 232-1355 is still on Yelp and Yahoo (`outreach/DIRECTORIES.md`); 360-799-9312 was on his 2024 Hometown Values ad; 797-5831 isn't his at all, yet it was on Yellow Pages, Nextdoor, his GBP's additional phone and a Google Ads call asset (that one fixed 2026-10-16). Never use any of them |

Settled by Mikey on 2026-10-05:

- **The schema's hours.** His Google Business Profile says open 24 hours, 7
  days, so the schema's `openingHoursSpecification` (24/7) matches it. That's
  quotes and texts; appointments stay "weekday afternoons and Saturdays" in
  copy, as on the terms page and in `llms.txt`.
- **Licensed and insured.** He is neither. It appears nowhere on the site;
  keep it that way.

Still **unconfirmed**, ask Mikey before writing it:

- **What's in a Clean Club visit, and how long one takes** (see the call page
  section).

**Prices have their own file: `PRICING.md`.** It has the price book, what
old quotes and printed pieces are honored at, and the checklist for the next
change. `tools/check-site.py` holds the same book in `PRICE_BOOK` and fails on
any retired price, so a price change starts there.

**Changing one of these means changing it everywhere,** including the JSON-LD
`"text"` fields in FAQPage blocks and `llms.txt`. Grep the whole repo, don't
edit the page you're looking at.

## Voice

Mikey writes like a person who details cars, not like an agency describing one.
The test: could he say this out loud to someone in their driveway?

**This is the voice:**

> "I'd rather redo a car than have a review I have to explain."
> "No judgment at all — I've seen everything."
> "Stay in your PJs."
> "War Zone / Really rough"

**This is not, and it's the failure mode to watch for:**

> ~~"Three Steps. Zero Effort. One Jaw-Dropping Car."~~
> ~~"Open the Door and Grin"~~
> ~~"You run your hand down paint that feels like glass."~~

Rules that follow from that:

- **First person, always.** "I come to you", not "we come to you". It's one guy.
  Buttons say **"Get My Instant Quote"**, not "Get Your". Headings can stay
  second person — a heading describes what happens to the reader.
- **Don't narrate the customer's emotions.** Say what happens in the driveway.
  "We walk around it together and I fix anything you point at" beats "you'll be
  grinning ear to ear."
- **Concrete beats superlative.** "Sanding grit embeds in the lower panels over a
  winter" is worth more than "showroom shine."
- **No agency words:** seamless, elevate, unlock, transform, jaw-dropping,
  bumper-to-bumper-perfection. No "it's not just X, it's Y."
- **No claim nobody checked** (2026-11-29). On that day the site still said
  "All of Snohomish County", "better availability, faster response" for one
  town (every town books from the same calendar), "most clients ..." (a tally
  nobody kept), a text invoice link (it's cash, check, Venmo or Zelle), that
  polishing handles rock chips (the scratches post says chips are touch-up
  paint) and "X cars catch hell ... working overtime" on four pages. The
  second pass (2026-11-30) found more: trucks "most of what I do" in five
  towns, "I work Wednesday through Saturday", "nobody else does it
  consistently", a referral discount "most months" that isn't in the price
  book, a 1 to 1.5 hour exterior, "pet hair included" at $249, and a car he
  doesn't own. A line goes up only if the facts table, the price book or
  Mikey backs it. `UNBACKED` in `check-site.py` fails each of those patterns.
- **Write it like his texts** (Mikey, 2026-12-21: the pages were "too ai
  unnatural"). Plain sentences, one thing each: "I'll get it as clean as it
  will go", "I can't guarantee how much will come up". Say what he can't
  promise. No slogan headings, no "No X. No Y." pairs, no invented scenes, and
  no section that repeats another. `/lake-stevens/` and `/services/` were
  rewritten first and are the model for the rest; the homepage wasn't part of
  that job. The service pages followed the same day (interior, exterior, paint
  correction, ceramic and its two town pages, pet hair, trucks, cost, how
  long, vs car wash, near me). The other eleven town pages followed the same day. Next: the blog,
  About and maintenance. `REWRITE` in `check-site.py` fails the phrases that came out.
- **"I detail every car" is the whole claim** (Mikey, 2026-12-21). Never "no
  crew", "no subcontractors", "just me" or "one-man", and nothing about who
  else is there.
- **Free touch-up within 3 weeks** is for every customer (Mikey, 2026-12-21).
  The terms page still says 48 hours: ask him before changing it.
- **Boats, paint gauges and ladders** came off the pages on 2026-12-21 because
  nothing backed them. Ask him before putting one back.
- **Never an em dash.** Not `&mdash;`, not the character, not in visible copy,
  meta tags, alt text, JSON-LD, code comments or JS strings. Mikey's call: a
  dash used as punctuation is the clearest tell that a machine wrote the
  sentence, and this site is one guy talking. Use what the sentence actually
  wants:

  | The dash was doing | Use instead |
  |---|---|
  | joining two whole sentences | a full stop. "Yes. I'm in Everett most weeks." |
  | an aside inside one sentence | a comma. "Bigger vehicles take more time, so I want your estimate accurate." |
  | introducing a list | a colon. "I bring the tools: extractor, polisher, product." (Not "water" or "power": the customer provides those unless there's truly none.) |
  | a true parenthetical | brackets. "I run a real trade (300+ cars, 5.0 stars) on this system." |
  | separating a title | the pipe. "Mobile Car Detailing Snohomish, WA \| See Your Price Now" |

  `tools/check-site.py` fails the build on any em dash in a served file, so a
  new one cannot reach the site without someone deliberately deleting a check.
  En dashes in number ranges are fine and are left alone: `$369–$449`,
  `3–5 hours`. Those read as ranges, not as punctuation.

## Say the guarantee four times, not thirteen

"You don't pay until you love it" is the strongest thing on the site and it was
on the homepage 13 times, which reads as protesting too much. It belongs in
exactly four places, where a customer actually hesitates:

1. the hero
2. the price reveal inside the quote calculator
3. the Love It Guarantee section
4. the final CTA

Anywhere else, use the slot for a fact that appears nowhere else — same detailer
every time, exact price not a range, door jambs and glass included.

Same discipline for scarcity: **one** claim, and it's the live **"Next opening:
Thu, Oct 1 at 1:00 PM"** line (`data-next-opening`, filled by `site-stats.js`
from his real calendar). No fixed weekly number: "12 cars a week" was retired
on 2026-09-29 because his real week holds about 7, and 7 reads as part-time.
Not "limited spots" or "a few a week" either. Write the element's fallback text
so it stands on its own when the calendar can't be reached.

## Reviews and testimonials

**Every quote on the site is a real review, word for word.** On 2026-10-27
`/reviews/` turned out to carry a quote that wasn't on Google ("James Bell"),
one rewritten under a real reviewer's name (Pat Job) and two with words added
(Flon R, Angela). It now lists all 38 written Google reviews in full, newest
first, first name and last initial, with the month (42 since Bryan and Yanai K., 2026-11-16). A new review goes on the
top the same way. Never shorten one into words they didn't say, add a town
they didn't name, or put a quote under "Google review" that isn't on Google
(the FTC's 2024 fake-review rule covers all of that). The one punctuation
change allowed is the house em dash rule. "Matt K." (homepage, maintenance,
Bothell) is a real customer who told Mikey directly, not a Google
review (Mikey, 2026-11-29). So it's signed "Matt K., a customer": no stars,
never under a Google label, never in the JSON-LD review data, one wording.
On 2026-11-03 five more turned up: a "Real Review" box on the Lake Stevens,
Mill Creek and Snohomish paint correction pages, Monroe ceramic and
Snohomish truck, each an invented customer ("Mark R.", "near Cavalero
Hill"). They now carry real Google reviews, and `check-site.py` fails on any
testimonial, blockquote or `reviewBody` that isn't on `/reviews/` word for
word. "Matt K." is its `NOT_GOOGLE` exception, which also fails his quote
with stars, a Google label, a `reviewBody` or any other wording.

## Online booking

Back on 2026-09-29, rebuilt so it can't cost a lead. The quote calculator shows
the price, then **"Pick my time"** (steps 7 and 8: three next openings, then
name, phone, town, street) or **"Text me this quote instead"** (the old phone
form). If the calendar doesn't answer, the price screen is just the phone form,
exactly as before.

- **The calendar lives in the dashboard repo** (`twillowdashbored`,
  `bkSlotAvailability` in `src/index.js`), not here. The site asks
  `/api/next-openings` and books through `/api/book`, the same engine his
  Bookings screen, his texts and his Google Calendar feed into.
- **A time is only offered if the job finishes before dark** at his longest
  time (sunset is computed, so it follows the season). Weekday Full Details
  drop out after the clocks go back on Nov 1 until his work lights are ready;
  that's a checkbox in Bookings → Settings.
- **Never same day.** Tomorrow's times close at 9 PM tonight.
- **A booking is a held request, and nothing texts them** (Mikey,
  2026-11-13: nearly everyone who gets a quote picks a time, often one he
  can't do, and he wants to text them first himself). The time they pick is
  held so nobody else takes it; step 8 says "Hold this time" / "Request ..."
  and the success screen "I'm holding [time] for you. I'll text you myself
  to confirm." His alert and the Bookings card say they haven't been texted.
  Tapping Confirm in Bookings sends the confirm text and reminders; Decline
  frees the time with no text. The old way (instant confirm plus a confirm
  text in the twelve towns, a "got your request" text elsewhere) is the
  "Text website bookings automatically" box in Bookings → Settings
  (`webAutoText`, off). The call page's Clean Club sign-ups still confirm and
  text at once: he's on the phone with them. The "Text me this quote
  instead" form still gets its automatic first text; ask him before changing
  that.
- **More than one car** (Mikey, 2026-11-13): the done screen has "+ Add
  another car". It starts the calculator over at the car, keeps their name,
  phone, town and street, asks the calendar again (the time just held is
  gone), and the next request's notes start "Car 2 for the same person.
  Already sent: ..." so he sees they go together. Each car is its own
  request at its own price; he sorts out the timing by text. No two-car
  slot: two Full Details is about 9 hours, which no slot of his holds.
- **A street without a house number is allowed.** His alert tells him to ask.
- **Holidays off** (Mikey, 2026-11-27): Dec 24, 25, 26, 31 and Jan 1 offer
  no times. They're `HOLIDAYS_OFF` in the dashboard worker (not his saved
  days off), and `/api/next-openings` returns the breaks still ahead as
  `away`. The calculator's step 7 shows a "Gone for the holidays" card with
  string lights and a row where each break falls in the list; the "Next
  opening" lines say why the date jumps. It all hides once the dates pass.
  Next year's breaks are his call: add them there.
- Anything on his Google Calendar blocks a time. That's his off switch.

## The quote starter and the embedded calculator

Mikey, 2026-12-21: the quote calculator should be the main thing on every
selling page, high up, as an embed, **but the homepage is never an embed**. It
keeps its own calculator built in and is the master copy.

- **How it works.** A page carries "What are you driving?" with three vehicle
  buttons near the top (`id="booking"`). A tap opens the calculator over that
  page (`/qqc-starter.js`) with the car picked; every other link ending
  `#booking` on the page opens it too. The calculator is `/qqc-embed/`: noindex,
  loaded on the first tap, not in the sitemap or `llms.txt`.
- **After any change to the calculator in `index.html`, run
  `python3 tools/qqc-embed.py --apply`.** It rewrites the embed and every
  page's starter; `check-site.py` fails until you do. Never edit
  `qqc-embed/index.html` or a stamped starter by hand (templates:
  `tools/qqc-embed/`).
- **It remembers a quote** (2026-12-22). Once someone has seen a price, their
  choices, car and notes stay on their own device for 30 days (`QUOTE_KEY` in
  the calculator), and the first two screens offer "Your quote's still here".
  Never a name, number, street or the price itself: it's worked out again from
  today's `PRICE`. Sending or booking clears it. The Journey shows `Came back
  to their quote`. Test: `node tools/quote-memory-test.cjs`.
- **Test it:** `NODE_PATH=$(npm root -g) node tools/qqc-embed-test.cjs /everett/`.
  It fakes the calendar and the lead form, so it never books anything.
- **Tracking runs through the page, not the frame,** so a lead from Everett says
  Everett and nothing counts twice. `Opened the quote calculator` in the
  Journey and `qqc_open` in GA4 count the opens.
- **Live on all twelve town pages** (Everett first, the other eleven the same day
  at Mikey's word). Next, if he says so:
  Services, near-me, cost, pet hair, and Interior and Exterior. Not on paint
  correction, headlights, maintenance or ceramic (the calculator doesn't
  price those) or the legal pages. To add one, see the top of `tools/qqc-embed.py`.

## The call page (`/onbored/`)

Built 2026-10-03 at Mikey's request. He texts it while he's on the phone with
someone who asked about a detail and walks them through it: their car, their
one-time price first, then the Clean Club tabs (every 8 or every 4 weeks).

- **Unlisted on purpose.** `noindex`, nothing links to it, and it is not in
  `sitemap.xml`, `llms.txt` or the About list. That's the one exception to "a
  new page goes in all three". `/onboard/` redirects to it with the query
  string, because that's how people type it after hearing it.
- **The deal** (Mikey, 2026-10-04): joining makes the first visit a Full
  Detail at $270 off, $99 for a clean sedan, whatever they called about (a club
  keeps a car up, and you can't keep up one that was never reset), then $125 a
  visit every 4 or 8 weeks. They keep their next 3 club visits or pay back $90
  for each one skipped, never more than $270, and nothing is owed if they
  cancel before the first visit. It launched the day before at $150 off, keep
  2, $75 each; anyone who signed that keeps it, because each sign-up stores its
  own numbers. It's a contract people sign: don't change a word of it without
  him.
- **The dashboard worker prices it and owns the words.** `CLUB` and
  `clubTerms()` in `twillowdashbored/src/index.js` work out the price and
  return the seven lines of terms for that exact car; the page shows them and
  the worker stores the same lines against the name they type. Change a word
  there and bump `CLUB.terms`. The page's own `PRICE` and `CLUB` are for
  display only, but they're one more copy of the price book, so a price change
  lands there too.
- **The card is Stripe's.** Saved on Stripe's hosted page in setup mode
  (nothing charged), switched on by `STRIPE_SECRET_KEY` on the `texting`
  Worker. Until that's set, sign-ups still book and his alert says the card is
  missing. Nothing ever charges a card on its own: a payback is Mikey, in
  Stripe, after the text the terms promise. Tools → Clean Club in a
  conversation works out what they'd owe.
- **White, not the site's black** (Mikey, 2026-10-04: the dark version threw
  him off on a phone). Black type on white, and the brand red only on what to
  tap and what they save, so "tap the red button" always has one answer. Its
  logo is `/images/logo-header-light.png` (black MOBILE DETAILING); the dark
  site's logo has white lettering that vanishes on white. On the price screen
  the main button is pinned to the bottom of the phone, because the club card
  runs taller than one screen.
- **Rain-Ready shows here too**, because a club first visit is a Full Detail.
  It has its own copy of `RR_END` (see Offers and countdowns).
- **What a club visit includes is unconfirmed.** The page and the terms say "an
  upkeep detail, inside and out", which is all the site has ever said. Ask
  Mikey before listing what's in one.
- Times come from the same `/api/next-openings` as the homepage, so everything
  in Online booking applies as-is. The phone script is `outreach/CALL-SCRIPT.md`.

## The service area

Base is **Snohomish, WA 98290** (`47.9129, -122.0982`). Mikey is in these twelve
towns most weeks — they're the pins on the homepage map and the `tier: 'yes'`
entries in the `TOWNS` list inside the `#service-area` section:

> Snohomish · Lake Stevens · Everett · Monroe · Mill Creek · Marysville ·
> Bothell · Duvall · Mukilteo · Woodinville · Granite Falls · Arlington

- **Lynnwood and Edmonds are NOT served.** They sit in the "ask me" tier on
  purpose. Don't add them to the served list, to `areaServed`, or to any "towns
  I serve" copy without Mikey saying so — he was asked directly and said no.
- "Ask me" towns are ones he sometimes reaches. Never promise them.
- **No travel fee anywhere in the area**, and the price is the same in every town.

Four places have to agree when the area changes: the `TOWNS` list, `CITIES`
in `tools/build-entity-graph.py` (it writes `areaServed`, each town with its
own county, into every page's JSON-LD; rerun it with `--apply`), the map SVG,
and a city page for each `TOWNS` entry with a `p:`. `check-site.py` fails if
`TOWNS` and `CITIES` name different towns. The map is
generated — run `python3 tools/service-area-map.py` and paste the result over
the `<svg class="sa-map">` block rather than nudging pin coordinates by hand.

## Offers and countdowns

**The live offer is the gift card bonus** (Mikey, 2026-11-25): buy a gift
card for an Exterior ($199), Interior ($249) or Full Detail ($369) by
**December 24, 2026** and the buyer gets a bonus card for their own car, $40,
$50 or $75. **Neither card ever expires** (RCW 19.240.020; Mikey picked that
over a dated coupon). It's the homepage's `#gift-cards` section, which hides
itself at midnight Pacific going into December 25, plus GBP posts 36, 37 and
12 and Instagram W06. People ask through the section's form (Mikey,
2026-11-26: an sms: link does nothing on a computer), which posts to `/submit`
like the ceramic calculator: no `total`, `smsConsent:false`, so he gets the
alert and texts them himself; on a phone the number is also a text link.
Made in the dashboard. `PRICING.md` has
the terms. Don't change the amounts or the window without him.

**Rain-Ready is off the site since 2026-11-25 but still honored.** The hangers,
postcards, Treat Street cards and two GBP offer posts printed it, so a visit
from one of their QR codes (`RR_PRINT` in the calculator: doorhanger, postcard,
sharedcard, treatstreet) still gets the extras on its own, and the call page
shows them only with `?rr=1`. Everything below about Rain-Ready describes that
dormant code.

**Rain-Ready Full Detail,** on the homepage from 2026-09-28 to 2026-11-25 at
Mikey's request. It's the door hanger's version: book a Full
Detail by **December 31, 2026** and ceramic wax, RainX and RainX Anti-Fog come
free (worth $508, from $369; Mikey swapped anti-fog in for the exterior polish
on 2026-10-15, at the same $30, before any offer piece was printed). It's the **booking** date that counts: a job
booked by Dec 31 can be done as late as **January 31, 2027** (Mikey,
2026-09-29), because weekday Full Details don't fit before dark in November and
December and there aren't enough Saturdays to go round. Its section (`#rain-ready`) came out of `index.html` on
2026-11-25 for the gift card section; what's left switches off on its own at
midnight Pacific going into January 1:

1. (gone) the `#rain-ready` section
2. the quote calculator: `RR_END` / `RR_FREE`, which put the three extras on
   any Full Detail at $0 and label them "(free, Rain-Ready)" in the text and
   email Mikey gets

**Not on the first screen** (Mikey, 2026-11-14: "remove the offer from the
screen"). The gold Rain-Ready card above the hero headline (`.mh-rr`) came
out so the headline is the first big thing a visitor sees. Hanger and
postcard QR codes land on `#booking`, past the hero, where the calculator's
own line still shows the offer, so scanners lose nothing. Ask him before
putting an offer back above the headline.

The section's script holds its own copy of the end date. Change one, change
both. The call page (`onbored/index.html`) has a third copy, `RR_END`, for
the extras it shows on a Clean Club first visit: same date, same switch-off.
Don't widen it, extend the window or swap the extras without Mikey; it's
the same promise the hangers and postcards make. After January 1 take the
dormant code out rather than leaving it.

**The switch-off is tested** (2026-11-03; since 2026-11-25 `node tools/offer-switchoff-test.cjs`, which also checks the gift card section ends Dec 25 and Rain-Ready only reaches print visits): the old `rain-ready-switchoff-test.cjs`
(serve the repo on :8766 first) fakes the browser clock at 11:59 PM Dec 31
and 12:01 AM Jan 1 and drives a sedan Full Detail to the price screen. Both
passed: extras free before, gone after, $369 either way. Rerun on
2026-11-16 after the held-request, add-another-car and first-screen changes
(PRs 308 to 310): both passed again. Run it with `NODE_PATH=$(npm root -g)`
when no local Playwright is installed. Rerun it after any
change to the calculator before January. The January cleanup, once it's past:
the `#rain-ready` section and its script, the
`content-visibility` line for it, `RR_END` / `RR_FREE` / `rrLive` / `rrOn` /
`syncRainReady` and every branch on them in the calculator (the "(free,
Rain-Ready)" labels and the one-line extras row), the `rain_ready` prefill
button handler, `RR`/`RR_END` and the extras row in `onbored/index.html`, and
this test file. `PRICING.md` keeps what the offer promised, for quotes saved
before the end.

**The $50 weekend deal** (Mikey, 2026-10-24) ended at midnight Pacific going
into Mon Oct 26, 2026, and its code (`DEAL_OFF` / `DEAL_END`, the `data-deal`
hero chip and card bar) was taken out of `index.html` on 2026-10-27.
`PRICING.md` keeps what it promised, so a quote saved before the end is
honored at the price it says. A new deal is Mikey's call.

**The maintenance page has its own offer** (`/mobile-auto-maintenance/`): a
free 30-point inspection with an oil change booked into a Friday-through-Monday
slot. Mikey kept it on 2026-10-05. It names its window, which is the rule
below, and since he never works Sunday there are no Sunday slots to take.
Its button is a text on a phone and a short form on a computer (2026-12-22),
sent like the gift card form: no total, `smsConsent:false`, he texts them.

**The Hometown Values ad has its own offer** (Lake Stevens holiday issue,
Mikey 2026-10-21): $69 off a Full Detail, $300 sedan, booked by Dec 31, 2026,
for magazine readers only. It doesn't go on the site; see `PRICING.md`.

The old free-exterior Fri-Mon offer is parked whole in
`_disabled/free-exterior-offer.html`. Keep the rule it taught: **don't write
copy that implies a one-off deadline** for something that runs every week, the
second visit makes a real deadline look fake. Name the window instead.

## City pages

Twelve of them, one for every served town, plus three service pages nested
under a town (Monroe and Mill Creek ceramic coating, Snohomish truck
detailing). They share process
steps, FAQ answers, pricing and footers — that's correct and it's what keeps the
facts consistent. What must be **unique** per city is the intro prose and the
neighborhood sections.

The failure mode is mad-libs: taking Snohomish's paragraphs and swapping SR-9 for
US-2. Write from something only true of that city — Stevens Pass ski traffic and
sanding grit on US-2 through Monroe; salt film off Port Gardner and Boeing shift
schedules in Everett; HOA rules in Mill Creek; gravel roads in Duvall.

**No more town-plus-service pages** (2026-11-29, Mikey's yes, after a video
on sites sunk by mass-produced AI pages). Seven of them (Lake Stevens and
Mill Creek interior; Lake Stevens, Mill Creek and Snohomish paint correction;
Everett exterior and interior) were 53 to 73% the same text once the town
name was swapped, the pattern Google's scaled-content policy goes after, and
between them had 29 impressions and no clicks in three months. They now
forward to `/services/interior.html`, `/services/exterior.html` and
`/paint-correction-snohomish-county/` (canonical, an instant refresh and a
script, since GitHub Pages can't send a 301) and are out of the sitemap and
`PAGE_SERVICE`. Their own lines were the "catch hell ... working overtime"
template, so nothing moved to the town pages. One strong page per service,
one per town. `check-site.py` fails any two indexable pages that share more
than half their 8-word runs once town names are swapped (city pages sit at
27 to 47%).

Keep city pages **900+ words**. Everett is the biggest market and was the
shortest page on the site.

**Granite Falls went live 2026-10-27** (Mikey: ship it now, not November).
Adding a town page is the same steps it took: set `p:` on its `TOWNS` entry,
turn its homepage chip into a link, add it to the About list, two neighbours'
footers, `sitemap.xml` and `llms.txt`, add it to `PAGE_SERVICE` in
`tools/build-entity-graph.py` and run that with `--apply` (it writes the
page's Service node), re-read it against the facts table, then run
`check-site.py`. City pages stay at 1 to 2 a month.

## The blog (`/blog/`)

Moved onto the site on 2026-10-05 (Mikey: "go ahead"). `blog.mikeysdetailing.com`
was a one-off Netlify deploy from April 2026 (project `mikeysqqc`) that still
quoted $130/$160/$260, a 2–4 hour full detail, a 30-second quote and "I bring
water, power", and AI answers were repeating it. Five posts moved, rewritten
against the facts table: coffee stains, pet hair, how often to detail, smells,
headlights. The other five redirect to the pages that already cover them
(ceramic coating, mobile detailing vs a car wash, and the Monroe, Lake Stevens
and Everett posts to those city pages), because a second page on the same topic
competes with the first in search.

- **The redirects** are `tools/blog-redirect/_redirects`, deployed to the
  Netlify project `mikeysqqc` by dragging the folder onto its Deploys page.
  That's Mikey's step; until it's done the old blog keeps its wrong prices.
  Check it with `curl -sI https://blog.mikeysdetailing.com/`: a 301 to
  `https://mikeysdetailing.com/blog/` means it's done.
- A post is one more copy of the facts table, and check-site reads it like any
  other page. A new post goes in the `/blog/` index, `sitemap.xml` and
  `llms.txt`, with a `BlogPosting` node like the others (the generator keeps it).
- **Headlight restoration and odor removal have no published price.** The posts
  say "text me a photo" and he quotes it. The old blog's $75 and $80–120 were
  never in the price book; don't print a price until Mikey sets one.
- These moved; they weren't new pages.
- **About one new post a week** (Mikey, 2026-10-27: "keep scaling SEO"). The
  one-a-month cap was there to stop city pages looking like doorway spam, and
  a how-to post carries no such risk. City pages stay at 1 to 2 a month. Each
  post answers a question people search, links to the money page it feeds
  (paint correction, interior, ceramic), gets a link from that page back, and
  is written from what Mikey actually does: no invented stories, no price he
  hasn't set. First one: `can-scratches-be-buffed-out` (feeds paint
  correction; the "113 searched his profile for it in September" behind that choice
  looks like two days of automated or desktop checking, Sep 22 and 23, per
  `reports/2026-10-27-rnd-money-map.md` section 5, so don't lean on it). The
  queue, with why each one, is section 6 of
  `reports/2026-10-27-seo-research.md`; cross each off there as it ships.
- **Mikey reads every new post before it goes live** (2026-11-29, after a
  video on a site that never recovered from a penalty for one-shot AI posts).
  Nothing publishes on the schedule alone. Each draft carries one or two
  questions about his own work (the worst one he's done, what actually got it
  out), and his answer goes into the post in his words. That first-hand line
  is what a machine-written post can't have. `drafts/README.md` lists the
  questions for each waiting post.
- **Posts written ahead wait in `drafts/`** (not served, skipped by
  check-site). `drafts/README.md` has the publish order (one a week), the
  steps and the exact lines for the index, `llms.txt`, the sitemap and the
  link back. The RV post went live 2026-11-10, how to pick a detailer
  2026-11-16, detailing before you sell 2026-12-21. Waiting for Mikey's read
  and his answers: vomit smell, wax vs sealant vs ceramic.
- **Fixed 2026-10-08 (Mikey's yes):** `blog.mikeysdetailing.com` now 301s
  every old post to its new home (deployed to `mikeysqqc` through the Netlify
  connector), `mikeysquote.netlify.app` 301s to `/#booking`, and MyQqc's
  `index.html` is the redirect page. History below.
- **Still live on 2026-10-07:** the redirect hadn't been deployed, and two
  copies of the old quote widget (Interior $160+, Full $260+) were up too:
  `mikeysquote.netlify.app` and `mikeygabmiller.github.io/MyQqc/`.
  `tools/old-quote-redirect/` is their fix, and `reports/2026-10-07-aeo.md`
  has the steps, with the GBP Services entry that still said "from $200".
  A session's Netlify deploy needs Mikey's explicit yes (the safety check
  stops it otherwise). Still up on 2026-10-08, and Search Console had its
  Lake Stevens post on page one (76 impressions at 10.0) with the old prices.
  The redirect file covers all ten old posts (checked against the live blog
  that day). Of the 16 Netlify projects a name search finds, only `mikeysqqc`,
  `mikeysquote` and `mikeyscrm` serve anything; the rest return 404.
  `mikerealsite` still lists mikeysdetailing.com as its domain, but the
  domain points at GitHub Pages, so it serves nothing. Leave it alone.

## SEO copy

- **Meta descriptions under 155 characters.** Google cuts past that. Front-load
  city, service and price so they survive the trim. Fifteen were over; the
  longest was 260.
- Titles follow `Mobile Detailing <City>, WA | Mikey's Mobile Detailing`.
  Everett and Bothell are testing `Mobile Car Detailing <City>, WA` since
  2026-10-05 (`reports/2026-10-scoreboard.md`): roll it out to the other city
  pages if they move by the November pull, put it back if they don't.
- **Search Console's real numbers** start in `reports/2026-10-scoreboard.md`
  (pulled by hand 2026-10-07). Windsor's free plan allows one source: Mikey
  moved it from Google Ads to Search Console on 2026-10-15, but on 2026-10-16
  the connected source was the Business Profile (Search Console said no
  account selected). So GBP is the Windsor pull, and Search Console, Ads and
  GA4 are read by hand; check `get_connectors` before assuming either. Everything
  Ads had up to then is in `reports/2026-10-15-google-ads.md`. The
  scoreboard has the title test's before-picture, the position 5–15 watch list, and six pages
  live since May with no impressions in three months (near-me, pet hair, vs
  car wash, two city interior pages, Monroe ceramic; the two interior pages were
  folded into `/services/interior.html` on 2026-11-29). Read URL Inspection's
  status for those before rewriting them. Semrush got the small towns wrong;
  use Search Console for rankings.
- **The FAQ schema is built from the visible FAQ** (since 2026-10-07, when 23
  pages had drifted and some hidden answers were wrong: 8 towns, "25-50% more"
  for an SUV). `tools/build-entity-graph.py` reads the questions a reader can
  see (the answer-first box, `.faq-item`, `details.faq2-item`, or `h3` pairs
  under a "Common Questions" `h2`) and writes the `FAQPage` from them. Edit the
  visible answer and rerun it with `--apply`; `check-site.py` fails until you
  do. There's no such thing as a schema-only question: most AI crawlers strip
  `<script>` and never see it. Put it on the page or leave it out.
- **An answer names who's answering.** Every answer-first box says Mikey's
  Mobile Detailing and the place in the same paragraph as the answer, because
  an engine lifts the paragraph, not the page. The October panel: his pages
  shaped answers to two question prompts that never said his name.
- A page's JSON-LD `WebPage` name and description are its `<title>` and meta
  description, byte for byte. After changing either, run
  `python3 tools/build-entity-graph.py --apply`, or `check-site.py` fails (15
  pages had drifted on 2026-10-05).

## The logo

Picked by Mikey on 2026-09-28: a red 4x4 with MIKEY'S across the grille and
soap foam at the tyres, over MIKEY'S (Racing Sans One, red, white outline) and
MOBILE DETAILING (Barlow Condensed) between red rules. No curved type.
Everything lives in `social/brand/logo-final/` with a README saying which file
goes where. The generators read `social/brand/logo.svg` (dark backgrounds),
`logo-light.svg` (cream or white, the hanger and postcard backs) and
`logo-icon.svg`; the site serves its copies from `/images/`. The truck is
built from the full-size Canva image in `logo-final/source/`: at 300 dpi the
side-by-side logo is sharp to ~12 in wide, the stacked one to ~5 in. Its
grille is still close to a real Bronco's: redraw it before a big print run.

## Instagram and Facebook posts

They live in `social/`, which is not served (`_config.yml` excludes it). Read
`social/PLAYBOOK.md` before making or changing a post: it has the weekly
rhythm, the caption shape, the photo privacy rules and the Rain-Ready offer.

- **Posts follow this file.** Same facts table, same voice, no em dashes. A
  post is one more copy of the facts, so a fact change lands there too:
  `social/tools/posts.cjs`, then re-render.
- **Edit copy in `social/tools/posts.cjs`**, never in `social/CAPTIONS.md`,
  which the renderer rewrites. `npm run render` in `social/tools`.
- **No readable plates, house numbers, faces or names** in any photo. New
  photos get blur boxes in `social/tools/prep-photos.cjs`; look at the output,
  zoomed in on every box (album photos use a stronger blur because at 1600px
  the old one let plates read through).
- **Job photos come from Mikey's shared Google Photos album, and everything in
  it is cleared for posting** (Mikey, 2026-10-09: "all photos in the album are
  ok"; he only adds cars whose owners said yes). `npm run album` pulls new ones
  into the git-ignored `social/inbox/`; the album link is never committed (the
  repo is public). `social/photos/album-seen.json` lists what's been reviewed.
- **Give before you ask.** Most posts are tips, techniques, myths or Mikey's
  own stories, useful to someone who never books. At most one post in four
  asks for anything. Never invent a story; stories come from his answers.
- **Only the twelve served towns** on the map or in copy. The renderer strips
  the "ask me" tier from the map for that reason.
- **Automated posting is live** (built 2026-10-09; "What's built" in
  `social/AUTOPOST-PLAN.md` has the ids). The Make scenario "Social
  publisher" posts Instagram (`@mikeysdetailing_sno`) and the Facebook Page at
  6:30 PM Pacific from `social/queue.json`, which `social/tools/queue.cjs`
  writes, and the Google Business Profile (four a week) from post 9 of
  `outreach/GBP-POSTS.md`. **Instagram/Facebook posts need their id in
  `APPROVED`; Google Updates post on their own,** and offers
  wait for Mikey's yes. An unapproved post is skipped silently (17 were,
  Nov 3 to Dec 13, 2026), so ask him for the next batch before the approved
  ones run out. The Facebook sign-ins need renewing (asked 2026-12-21, see
  `social/AUTOPOST-PLAN.md`). Nextdoor
  has no API for a small business, so it stays a paste.
- **No offer is in the posts now** (the Rain-Ready one, B07, was deleted
  2026-12-21). Don't add one without Mikey saying so.

## The site header

One header on every page (Mikey, 2026-11-07): the truck logo, a menu, a red
call button on phones. Until then 41 pages (every city page, every blog post,
Services, the guides) showed a text "Mikey's." with no menu at all, and three
had a two-row header. The template is `tools/site-header/header.html`;
`python3 tools/site-header.py --apply` writes it into every served page
between its markers, and `check-site.py` fails on a page whose copy differs.
Change the menu there, never in a page. The homepage, About, Reviews,
Maintenance, the legal pages and `sms-opt-in` keep their own `#mikeyHeader`
(the homepage's links are in-page anchors and its hero is sized around it);
the call page (`/onbored/`) stays without one on purpose. A new page gets the
header by running the script after the page exists (start it with the old
text-logo header, or paste the markers).

## The service pages (interior first)

`/services/interior.html` was rebuilt 2026-11-16 to the ceramic page's
standard: his own job photos (`images/job-*.webp`, made from
`social/photos/`, which are already cleared and blurred), price by size up
top, real reviews, and a **size picker** that opens the homepage calculator
with the service and size already picked: `/?quote=interior&size=suv#booking`
(`MikeyQQC.start` in `index.html`; `quote` is interior, exterior or full,
`size` is sedan, suv or van). It lands on the condition question, never on a
price: the price screen is the only place a price is worked out. The page is
written by `python3 tools/page-gen/interior.py` on top of
`tools/page-gen/lib.py`, which lifts the shared CSS, tracking and footer from
the ceramic page. The output is plain HTML and can be hand-edited, but then
change the script too or the next run undoes it. Exterior, Full Detail and
paint correction are next, the same way (`reports/2026-11-16-money-pages-handoff.md`).
What a basic interior includes is the list the old page already promised;
ask Mikey before adding to it.

**Exterior** followed on 2026-12-21 (`tools/page-gen/exterior.py`; Mikey read
the copy and said yes). It has no before and after pair because there isn't a
cleared exterior one yet. The Full Detail page is `/services/` itself: rebuild
it there, never as a second page.

## The condition photos (quote calculator, step 3)

Since 2026-12-09 each condition card has a photo (`images/cond-*.webp`) and
the cards are stacked rows, with no "+$30" / "+$60" on them (Mikey: they'll
know from the running total). Pretty Clean is his own Kia console
(`social/photos/console-dusty-before.jpg`). **Needs Work and War Zone are
AI-made**: that same console dirtied in ChatGPT (Mikey ran the prompts,
2026-12-09; no logos: the first War Zone had McDonald's on it), at Mikey's suggestion, so the
three read as one car getting worse. They show a condition, so they're never
captioned, posted or advertised as his work and never go in `social/photos/`,
same rule as the headlight hero. **Image tools:** Canva AI spends Mikey's
credits (they ran out 2026-12-09), so ask before using it. The Zapier
ChatGPT image edit is switched on but needs his OpenAI API key; until then
he runs the prompt in ChatGPT himself and sends the result. Swap in real dirty-console shots when he has them. The card words come from how customers describe their cars in his
texts; pet hair stays out of them because it's priced on its own. The line
above the cards doesn't mention it either (Mikey, 2026-12-21: too specific,
most people don't have any); the notes box's example text does.

## The headlight page (`/headlights/`)

Built 2026-12-08 for a $300 Meta ads test (`reports/2026-12-08-headlight-meta-ads-plan.md`),
then rebuilt the same day as a **standalone brand** at Mikey's ask ("just focus
on what's high converting"): Mikey's Headlight Restoration, white and sky
blue with one strong blue button (he didn't like the black), no site menu or "Find me on" row (skipped in `site-header.py` and
`check-site.py`). Everything else in this file still applies to it: real
reviews word for word, prices from `PRICING.md` ($129 a pair, $89 with a
detail), no unbacked claim, no em dashes. noindex, not in the sitemap or
`llms.txt`. Its hero is an AI-made before and after, unlabelled at Mikey's call
(2026-12-08: "I'm not saying it's my work ... it is accurate for what a
restoration looks like"); the page never calls it his work. Replace it with
his own before and after as soon as he has one, and never put the AI image in
an ad. The form is one screen (name, cell, car, town) that tells them yes,
never a question about where the haze is (Mikey: "they would know"). It
posts to `/submit` with no total and `smsConsent:false`. Why each piece is there:
`reports/2026-12-08-headlight-landing-research.md`.

**Its Google search campaign is live** (2026-12-10, Mikey: winter quarter
classes until 2 PM Mon to Wed make detailing too draining, so short fixed-price
headlight jobs fill those days). `Headlights - Search - 2026`, $8 a day,
$3.50 click cap, the seven ad towns, phrase and exact keywords, 61 DIY and
wrong-job negatives. **No call button on it** (Mikey: "I don't really want
to be called"): every click goes to the site. Built through Windsor's
Google Ads connection; settings, ids and the keep-or-stop rules are in
`reports/2026-12-10-headlight-google-ads.md`.

## The ceramic coating page

Rebuilt 2026-11-07 to the homepage's standard (Mikey: "as well built as my home
page"). Its own CSS (`.cc-*`), real photos of his work captioned as his work,
never as coatings (no coating photos yet: ask him for beading or 50/50 shots).
**Lead with what coating buyers want** (Mikey, 2026-11-07: customers "care less
about it being mobile and more about their cars being protected and easier to
wash and wash less"). So the headline is the benefit, "Protect the Paint for
Years. Wash It Less. Ceramic Coating.", and coming to them is a supporting
line, not the pitch. Same for any coating copy: posts, ads, the GBP service.
**It has its own quote calculator** (`#ccq`, 2026-11-07, Mikey: "a version of
the QQC"): size, tier, paint condition, then the tier's "from" price and the
lead form. It posts to the same `/submit` as the homepage with **no `total`**,
on purpose: the dashboard's first text reads a total back as the quote ("$850
for the..."), and a coating is quoted per car. Without one it reads "I got your
quote for the 2019 Toyota Tacoma - Pro ceramic coating." (checked against the
live branch's `quoteOpener`). Never send a total from it until Mikey sets real
per-size coating prices. **It sends `smsConsent:false`, so no automatic text
goes to a ceramic lead** (Mikey, 2026-11-07: "don't have an auto text
triggered yet"): he gets the alert and texts them himself. Ask him before
turning it on. The tier cards' buttons pre-pick the tier
(`data-ccq-tier`). Still waiting on Mikey: real Pro and Elite job times, whether Elite's "annual
maintenance check" is real, the "trucks and SUVs 15-25% more" rule, and tier
prices set from his hours and product cost (`PRICING.md`).

## Drafting a text for Mikey to send a customer

When Mikey asks "what should I tell this client", the answer ends with the
text itself **in its own plain code block**, nothing else inside it, so he
can tap copy and paste it into Google Voice (Mikey, 2026-11-22: "give for me
to copy and paste and keep doing that from now on"). Advice and warnings go
outside the box, never in it.

Write it the way he actually texts. Read from 298 texts he typed himself in
his 60 latest chats (2026-11-22), and the dashboard's voice stats over 630:

- **Short.** A typical text of his is about 83 characters and two sentences.
  A first draft four times that long read as "not me" to him.
- **No explaining.** He says what he'll do ("I can definitely get in there
  and work on those stains"), never the chemistry of why it's stuck.
- **When he can't promise a result,** his own lines are "I can't guarantee
  how much will come up, but you will definitely see a difference" and "I
  can't guarantee how many of the stains I can get out, but I can sure as
  heck try." Use that shape, not "I'll be straight with you".
- **His words:** "definitely", "swing by", "Any chance you can...",
  "I'll know for sure by EOD tomorrow", "Hey, it's Mikey." Emoji are rare
  (about 3 in 100 texts), mostly 😅. "No judgment, I've seen it all."
- **"Hey, it's Mikey." only when they don't know it's him yet:** the first
  text to a new number, or someone who hasn't heard from him in weeks. Not
  in a chat that's already going, and not after his missed-call text, which
  already says it (Mikey, 2026-11-23: "saying hey it's Mikey in a row is not
  natural"). Mid-conversation he just answers.
- **"You", never "ya"** (Mikey, 2026-11-22: he changed "for ya" to "for
  you" in a draft and asked for it to stick), even though "ya" turns up in
  his old texts.
- **Not his:** "Good news:", "Just flagging", "I'll be straight with you",
  "the standard I hold myself to", lecture-length apologies. Some long
  apology texts in his threads came from the dashboard's Polish button; don't
  copy them as his voice.
- **End on one question** that moves the job forward (which service, a day,
  photos), the way his do. **Only one question per text** (Mikey,
  2026-11-22: he cut the second question out of two drafts in a row). If
  you still need something else, like their town, say so outside the box
  and it goes in the next text.
- **A confirmation asks nothing** (Mikey, 2026-12-09). When they booked the
  time themselves, don't ask "does that work for you?": they picked it. No
  sign-off either ("Thanks for booking!" read as awkward to him). Shape that
  went out: "Hey, it's Mikey. Got your Full Detail booking for the CX-30,
  you're all set for Sat, Jan 2 at 8:00 AM. I'll reach out a few days before
  to confirm the time."
- **Name the service, not just the car,** in a first text about a booking,
  so they know what it's about if they've forgotten ("your Full Detail
  booking for the CX-30").
- **Don't answer their notes back to them** (Mikey, 2026-12-09). If they
  wrote "tree sap, it has a ceramic coating", he handles it at the job; the
  text doesn't promise how. And don't list what's free or included (Rain-Ready
  extras, add-ons) unless he asks.
- **Before drafting a website booking's text, check whether they chose a far
  date themselves.** If `/api/next-openings` had sooner times when they
  booked (the calculator shows three, then "See more days"), they picked it:
  leave out any "I may have something sooner" line. Only offer sooner when
  the far date looks like the first one they were shown.
- **He never taps Confirm in the dashboard** (Mikey, 2026-12-09: "anything
  that requires me pushing a button in the dashboard just isn't going to
  happen. I use it for texting and checking details"). He confirms by text.
  So don't hand him a dashboard step as the fix for anything; build it to
  happen on its own or do it yourself. (Confirm also sends its own text, so
  tapping it after a hand-sent confirmation would double-text them.)
- **A confirmed job goes on his Google Calendar, every time, without being
  asked** (Mikey, 2026-12-09: "it's much worse for something that I planned
  to not go on my calendar than for something that's already been
  rescheduled to still be on my calendar"). When you send a confirmation, or
  read texts where a day and time were agreed, check his calendar for that
  day (Google Calendar connector) and add the job if it's missing: title
  "Full Detail: Name (car)", the address, the longest job time from the facts
  table, marked busy, and the details and their notes in the description.
  Lean towards adding; a stale event is the lesser mistake. Not stupid about
  it, though: a quote, a "maybe next month" or a time they haven't agreed to
  isn't a job.
- **The dashboard puts jobs on his calendar itself** (connected 2026-12-09:
  his Apps Script, Bookings → Settings → "Put bookings on my Google
  Calendar"; `/api/gcal-setup` says `connected: true`). Every website booking
  lands as "❓ NOT CONFIRMED: ..." the moment it comes in, and jobs the texts
  agree go on from the day board. Two gaps a session still covers by hand:
  a booking whose day was **changed in the texts** keeps its old date on the
  calendar (the dashboard has no "move" for a booking; Kimball Hicks's said
  Dec 26 when the texts settled Dec 28, so the Dec 26 event was deleted and a
  Dec 28 one added by hand), and "NOT CONFIRMED" stays on a job he confirmed
  by text. A rerun of "Add my upcoming jobs now" puts a deleted booking event
  back, so check his calendar after one.
- Same facts table and no em dashes as everything else. Don't put a price in
  a text he hasn't set; say so outside the box and let him fill it in.

Reading his texts: `GET /api/thread?phone=...&peek=1` on the dashboard host
(the `peek=1` matters: without it, reading clears unread on his phone). Only
`kind: 'manual'` messages without `by` are ones he typed.

**Sending one he's approved:** `POST /api/send` with `{"phone","body"}`
on the dashboard host. It goes out from his number and lands in the thread
as his own text. Only after he says "send" to that exact wording.

## The Sunday week ahead

Mikey, 2026-11-22: "I want to do this every Sunday." A scheduled task
("Sunday week ahead") starts a fresh session at about 6 AM Pacific every
Sunday and does this. Anyone he asks for "my week" does the same:

1. **Read only non-archived chats.** `GET /api/threads` (rows with
   `archived` true are filed; skip them), then each one with
   `/api/thread?phone=...&peek=1`. Read the actual texts: a job agreed by
   text often isn't in Bookings and the thread's `appointmentAt` can be weeks
   stale (Don Granston's still said Oct 20 when he was booked for Nov 27).
2. **Cross-check** `GET /api/bookings` (confirmed and pending, Mon to Sun),
   his Google Calendar for the week, and what the website is still offering
   (`/api/next-openings?service=full&size=sedan`, and `interior`). A job
   agreed in texts but missing from the calendar means the site can book over
   it: say so. So does a calendar entry on a different day from the texts.
3. **Weather** (api.weather.gov for the job's town) for any ceramic coating
   or outdoor job with no garage. A coating needs dry hours after it goes on.
4. **What he gets, and nothing else:** a table of the week by day (who,
   what, time, where, price if set), then "Needs your attention" (missing
   time or address, calendar conflicts, rain, unpaid), then one draft per
   person who needs a text, each in its own code block, written to the rules
   above. No marketing, SEO or anything outside his week (his words: "don't
   bring up any other crap").
5. **Never send on its own.** He reads it when he's ready and says "send"
   per text. If he opens it hours later, re-read the chats first: it's a
   6 AM snapshot.

## Social links in the footer

Every footer has a "Find me on" row (2026-10-14, Mikey's ask): Google, Yelp,
Facebook, Instagram, YouTube, Nextdoor. It's one more pasted copy, so
`SOCIAL` in `tools/check-site.py` fails any page whose row differs, and the
`#business` `sameAs` in `tools/build-entity-graph.py` lists the same six.
Change all three together (and `llms.txt`).

- **Only listings that show (425) 600-7897 and no street address go in.**
  Linking a listing sends a customer to whatever it says. Checked 2026-10-14:
  Yelp is fixed (Yahoo, which copies it, shows 600-7897), so it went in.
  Left out: Yellow Pages and a second Nextdoor page (both show (360)
  797-5831, the Nextdoor one also "Lic. WA"), a third Nextdoor page named
  "Mikey's Auto Detailing", MapQuest and detailerdirectory (both show a street
  address), Yahoo Local (a Yelp copy). `outreach/DIRECTORIES.md` has the fixes.
- **Facebook is the Page ID URL** (`facebook.com/1404175872772078`), because
  the Page's username couldn't be read from a session. When Mikey or Muse
  confirms the short name, swap it in all three places.
- **Nextdoor is unclaimed**; the linked page is the one with his posts.
- **The Google profile's own social links** (Edit profile, Contact, Social
  profiles) are a Muse job with Mikey signing in: no connector here edits them.

## Fleet and dealership emails

Cold emails to businesses with vans, lots and fleets live in
`outreach/FLEET-EMAILS.md` (not served). They restate the facts table, so a
fact change lands there too. Same voice, no em dashes, only the twelve towns,
and nothing about being insured until Mikey confirms it.

## Directory listings

`outreach/DIRECTORIES.md` (not served) is the kit for the 15 directories in
GROWTH-PLAN.md SG6: the canonical name, phone, URL and twelve towns, what
each existing listing gets wrong, and paste-ready copy fitted to each site's
character limits. It restates prices and towns, so a fact change lands there
too, and then on every listing. No street address ever goes on a listing or
in that file (the repo is public on GitHub). Mikey submits them himself.

## Google Business Profile posts

`outreach/GBP-POSTS.md` (not served) holds the weekly GBP posts. The first
eight (Mondays 8:00 AM Pacific, Oct 12 to Nov 30, 2026) were **scheduled on his
profile on 2026-10-07** with GBP's own "Schedule this post" switch, entered by
Muse (a browser agent) with Mikey signing in himself. Don't schedule them again.

- A scheduled post is one more copy of the facts table, and it doesn't update
  itself: a fact change means editing or deleting the posts on his profile,
  not only the file.
- **Four a week, automated, from post 9** (Mikey, 2026-10-09: "4 google posts
  automated a week without me doing anything"). Mon/Wed/Fri/Sun at 6:30 PM
  Pacific through Make, reading each post's `**Goes up:**` date and text
  straight from that file (`social/tools/queue.cjs`); through Nov 30 the
  Mondays are the hand-scheduled eight. The **"GBP post writer" routine**
  (Wednesdays) writes the empty slots for the next two weeks and merges them.
  **Updates post without his yes; an Offer, or anything selling something new
  (gift cards), waits for it** (`GBP_APPROVED`). Nothing that goes up after
  Dec 31, 2026 mentions Rain-Ready, and a post goes up Fri Jan 1 so a
  Rain-Ready one isn't left on top.
- No phone number in post text (Google may reject the post); the Call now
  button uses the profile's number. Photos only from `social/photos/`, wide.
- Whoever posts signs in only with Mikey typing his own password. No saved
  Google password in a bot, and no cloud browser logging into that account
  on its own: GBP is where most of his leads come from.

## Door hangers

The print files live in `print/door-hanger/` (not served, `_config.yml`
excludes `print/`). Read its `README.md` before changing anything: it has the
ordering steps, the distribution rules and why each section is there.

- **A hanger is one more copy of the facts table.** Prices, 60 seconds, 300+,
  5.0 and the review count, the phone, the twelve towns, spigot and outlet: a fact change
  lands there too. Edit `print/tools/build-door-hanger.cjs`, then
  `npm run hanger` (and `OFFER=0 npm run hanger`) in `print/tools`.
- **It prints the Rain-Ready offer** with its own terms: book a Full Detail by
  **December 31, 2026** and mention the hanger (no code word). Mikey set that
  window; don't widen it or extend it without him. Reprints after that date
  use the `-no-offer` version.
- **Where to hang them** is `print/door-hanger/ROUTES.md`, generated by
  `python3 print/tools/hanger-zones.py` (Census blocks and incomes, only the
  twelve towns' ZIPs). It also writes `zones.geojson`; copy that to the
  dashboard repo as `public/hanger-zones.json` so the Hangers map matches.
- The generator exits with an error if copy spills out of the safe area,
  picks up an em dash or a banned claim, or the QR code stops decoding. Look
  at the previews anyway.

## Yard signs

`print/yard-signs/` (not served) is the plan and the source of truth: read its
`README.md` before changing anything about signs. It covers what to print, the
honest cost math, where signs go, the crew link, pay, and lead tracking.

- **The spot list** is `print/yard-signs/spots.json`, made by
  `python3 print/tools/sign-spots.py` (FHWA HPMS traffic counts, OpenStreetMap
  lights and stop signs, Census households). Every pin is placed on grass
  checked against the NAIP infrared photo and Meta's canopy-height map, off
  roads, rails, bridges and cemeteries; an approach with no such spot is
  dropped. About 1 to 2 pins in 10 still sit against a shrub or small tree the
  data can't see; Mikey's **Check** tab in the crew app (Good / Bad on the
  satellite photo, best spots first) is how those get caught, and the app
  learns from those marks (plus the crew's field results) using the 17 ground
  measurements each pin carries (`fx`). Change that set only with a new
  `FX_VERSION` in `sign-spots.py`.
  **Look at the pins after every change:** `python3 print/tools/sign-spot-check.py`
  draws them on the aerial photo. Copy the list to the dashboard repo as
  `public/sign-spots.json` after every run, same as the hanger zones.
- **The crew app** lives in the dashboard repo (`public/signs.html`, routes
  `/api/crew/*` and `/api/signs` in `src/index.js`). Helpers join from a link
  Mikey makes in Insights → Yard signs.
- **A sign is one more copy of the facts table:** the phone number, first
  person if any line ever speaks. No prices and no offer on a sign: 1,000 printed signs
  can't follow a price change, and the Rain-Ready offer stays on the hangers and
  postcards.
- **The roadside sign has no QR and no website** (Mikey's wording, 2026-10-02:
  MIKEY'S small in red / MOBILE CAR / DETAILING / 425-600-7897, no red band
  and no slogan line). Since 2026-10-02 it's black on **safety yellow** in Fira
  Sans Extra Condensed, chosen for distance: the words and the number read to
  about 68 and 82 ft (number 4.23 in tall, Mikey wanted it bigger; since
  2026-10-03 it's yellow Fira 700 on a black strip across the bottom), against
  46 and 64 ft for the old white sign with its 5 in Anton number. Judge a new draft on `python3 print/tools/sign-legibility.py`
  (feet a 20/40 driver can read it from), not on how tall the type looks.
  If a QR ever goes on a sign, it is
  `https://mikeysdetailing.com/?utm_source=yardsign#booking`; the dashboard tags
  a quote or booking from that visit **sign** and credits it. Don't change the
  `utm_source` without changing the dashboard.
- **Scaling it so Mikey only orders and pays** is `print/yard-signs/SCALE.md`
  (2026-10-09): one captain, a pickup bin, the calendar as the ceiling, the
  city-code and L&I checks that come before phase 2, and what the crew app
  still needs.
- **Only the twelve towns.** The Mill Creek Community Association's divisions
  are excluded as an HOA that pulls signs; don't add other HOAs to the script
  without Mikey or the crew's removal data saying so.

## Business card

`print/business-card/` (not served) holds the die-cut card: 3.5 x 2 in, cut
to the truck's outline so the roof and mirrors stick up out of the top edge.
Read its `README.md` first. Copy lives in `print/tools/build-business-card.cjs`
(`npm run card`), which also generates the cut line from the logo truck, so
never hand-edit `dieline*.svg`. Same rules as the sign: it's one more copy of
the facts table, and it carries **no prices, no offer and no review count**,
because a kept card outlives all three. Most cards go to strangers, so the
back is for reaching him: the phone, the twelve towns and a QR to the quote
calculator, nothing smaller than 7 pt (Mikey, 2026-10-01: not a glovebox cheat
sheet, and no "300+ cars" on the front). `RESEARCH.md` beside it has what
printers and the few real studies say goes on a card; read it before adding
anything to the back.

## Car window decal

`print/car-decal/` (not served) holds the decal for Mikey's own car (2026-10-05,
for a Temu UV DTF order): MIKEY'S, MOBILE DETAILING, `425-600-7897` and
`mikeysdetailing.com` (added at Mikey's request), white with a thin black
keyline on a square transparent PNG. Read its `README.md`
first. Copy lives in `print/tools/build-car-decal.cjs` (`npm run decal`), which
also writes the DIY versions: a one-colour cut SVG for a Cricut and a hand-cut
template on Letter paper. The back window gets that cut SVG and the rear
door windows a simpler one, MOBILE DETAILING over the number only, from
`build-side-decal.cjs` (`npm run side-decal`), which also writes
`one-sheet-cut.svg` with all three. Order that sheet from CarStickers in white
(2026-10-07: $30.87 shipped, against about $54 at Signs.com with its $25
shipping minimum). Same rules as the sign: one more copy of the facts
table, **no prices, no offer, no review count**. It goes on the outside of the glass and **never on the front
door windows** (RCW 46.37.410(2): nothing on a window that blocks the driver's
view). UV DTF is a short-term product on a car; the README says so and what
lasts longer.

## Air freshener

`print/air-freshener/` (not served) holds the paper hang-tag freshener Mikey
hands a customer at the walk-around, cut to the logo truck in two shapes until
he picks one: **A** (the truck alone) and **B** (the truck over MIKEY'S /
MOBILE DETAILING, recommended because it says what he does). Read its
`README.md` first. Copy lives in `print/tools/build-air-freshener.cjs`
(`npm run freshener`), which also makes the cut lines, so never hand-edit
`dieline*.svg`. Same rules as the card: one more copy of the facts table, no
prices, no offer, no review count. No name line either (Mikey questioned it on
2026-10-05; the logo already says MIKEY'S). The back is the phone, the twelve
towns and a QR with `utm_source=freshener`. Never a tree shape: Car-Freshner
owns it.

## Gift cards

Sold and tracked in the dashboard (Work → Get Paid → Gift cards, or Tools →
Sell a gift card in a conversation): each card gets a number like `ABCD-EFGH`
and a printable page at `/g/<token>` on the dashboard's domain. The printed
5 x 7 card is `print/gift-card/` (`npm run gift` in `print/tools`); it has
blanks for the number, never a printed one. Read its `README.md` first.

- **The terms are Washington law** (RCW 19.240.020): no expiration date, no
  fees, the unused value stays on the card, under $5 is cash on request. Never
  write "expires", "valid for", "non-refundable" or a fee on anything that
  sells a gift card.
- **A gift card is not an offer.** It's face value, no discount, so it doesn't
  need Mikey's yes the way a new offer does. A "buy $100, get $20" bonus would
  be an offer: ask him.
- **On the website since 2026-11-25** (the gift card bonus section, Mikey's
  yes). After December 24 it hides; whether gift cards stay on the site
  without the bonus is his call.

## Hometown Values magazine ad

`print/hometown-values/` (not served) holds a quarter-page ad (4.0625 x 4.75
in, measured off his 2024 proof) for Jim Lee's coupon magazine, built
2026-10-12. Read its `README.md` first: it has what the 2024 ad got wrong
(it ran in Monroe/Sky Valley, Oct 2024, with an old number, a typo and "from
$99"), Jim's 2026 rates and mailing schedule, and the plan (Mikey, 2026-10-14:
one issue, Lake Stevens holiday issue, mailing Nov 17 to 19 with art due Oct
23). Copy lives in `print/tools/build-htv-ad.cjs` (`npm run htv`).
It's one more copy of the facts table: prices, the 5.0 rating (no review
count, Mikey 2026-10-19), "no travel fee". It's the one print piece **without
the spigot-and-outlet line** (Mikey, 2026-10-19: not on the ad; say it on the
phone). It's written for the Lake Stevens edition only (headline; he's based
in Snohomish, so never "based in"). Its quote is Rose's, a customer who said it
to Mikey and gave her yes (2026-10-19): not a Google review, so never labeled
one; check it against her message. The "Matt K. · Google review" quote it had
before isn't among his 44 Google reviews: Matt K. is a real customer who told
Mikey directly (2026-11-29), so wherever it appears it's "a customer", never
Google. Never a made-up review (`REVIEW_IS_EXAMPLE` marks a placeholder).
**The holiday issue carries a magazine-only coupon** (Mikey, 2026-10-21:
$369 "won't convert" there): $69 off a Full Detail, $300 sedan / $340
SUV-pickup / $380 van-3-row, booked by Dec 31, 2026, mention Hometown Values
(`OFFER=coupon`, writes `ad-offer.pdf`, refuses to build from Jan 1, 2027).
It replaces the Rain-Ready extras on this ad, never both, and isn't a price
change: the site and `PRICE_BOOK` stay at $369, and `PRICING.md` (Magazine-only
coupon) says who gets $300. The calculator quotes $369, so this version never
says "your exact price". The Rain-Ready receipt it replaced is
`OFFER=rainready` (`ad-rainready.pdf`). Any other offer is Mikey's call;
`preview-SAMPLE-offer-not-approved.png` is only a sample.

## EDDM postcard

`print/postcard/` (not served) holds the 6.5" x 9" Every Door Direct Mail
card, and its `README.md` has the printer, the routes, the drop dates and the
ROI math. Same rules as the hanger: it's one more copy of the facts table,
copy lives in `print/tools/build-postcard.cjs` (`npm run postcard`), and it
prints the Rain-Ready offer with the hanger's terms (book a Full Detail by
**December 31, 2026**, mention the postcard). Mikey approved the offer on the
postcard on 2026-09-27; don't reprint it after that date with the offer on.
The generator also fails if anything touches the white mail zone or the EDDM
indicia leaves the corner USPS allows.

## Ordering print

When Mikey says "order the hangers" (or signs, or postcards), read
`print/ORDERING.md` first: it has each product's printer, menu path, options,
files and pre-payment checks. Orders run only in his own browser (Claude in
Chrome or the desktop app), never from a cloud session.

- **Never handle the card.** It's saved on the printer account or in Chrome.
  Don't type, read out, store or ask for a card number, CVV or password, and
  never put an address or card detail in this repo.
- **Stop at the final page** with the total (tax and shipping in) and click
  Place Order only after he says yes to that total. One yes, one order.
- Small batch first on anything new, and log every order at the bottom of
  `ORDERING.md`.

## Shipping

**Mikey wants work merged and live in the same session, not left sitting in a
draft PR.** Unless he says otherwise, finish the job: open the PR, mark it ready,
merge it, and confirm the change is actually serving on mikeysdetailing.com
before reporting done. Don't stop at "pushed" and wait to be asked.

**Show Mikey a before and after for anything a visitor can see** (Mikey,
2026-11-07: "in all changes to the site from now on, if they are visual,
display a before and after for me to see"). Screenshot the live version and
your version at the same spot, side by side with BEFORE and AFTER labels, at
phone width (390px, plus 360px if it's tight) and at laptop width if the
change shows there. Serve `origin/main` from a `git worktree` on a second port
for the before. Look at the images yourself first, then send them with
SendUserFile. Copy-only and schema-only changes don't need one.
The images are for him to see, **not a gate**: send them, then merge and
confirm it's live as usual (Mikey, 2026-11-07, after a session held a PR
for his yes: "I thought I made a rule that you merge all changes instantly").

**The one thing that waits for him is new writing** (2026-11-29): a new blog
post or a new page goes live only after Mikey has read it and said yes.
Corrections and fixes to existing pages still merge at once; list every
sentence you rewrote in the PR and in your report so he can read them.

That only works if the checks below are genuinely run first — merging fast and
verifying nothing is how a wrong price or a town he doesn't serve ends up in
front of a customer. Fast is the default; careless isn't.

**Run `python3 tools/check-site.py` before you merge.** It's the gate: it parses
every JSON-LD block, checks that the `#business` node is identical on every page,
and follows every internal link. It's what catches the drift this repo is prone
to — one edit that landed on the page you were looking at and nowhere else. On
2026-09-10 it caught Duvall and Woodinville filed under the wrong county in
schema on 35 pages, which no amount of reading the visible copy would have
surfaced. It also fails on any em dash in a served file, per the Voice section.
Since 2026-10-05 it passes clean, so any failure is yours. That day it also
learned the drift an audit had found by reading: a duration that isn't the
facts table's, a deposit, a retired claim (scarcity, a 24-48 hr turnaround, a
club schedule other than every 4 or 8 weeks), a business "we" or an agency
word, a "Get Your" button, a meta description over 155, a city page under 900
words, the guarantee in a fifth place on the homepage, a served-town list that
disagrees with the generator, and any page a rerun of
`tools/build-entity-graph.py` would change. When a rule is wrong rather than
the copy, fix the rule and say why in its comment; don't delete it.

**Deploying is automatic.** GitHub Pages serves `main` (confirmed 2026-09-10:
a merge to `main` was live at `mikeysdetailing.com` within a couple of minutes,
no workflow file involved). `CNAME` holds the domain. To verify a deploy, poll
the live URL for something the change added rather than trusting the merge:

```sh
until curl -s https://mikeysdetailing.com/ | grep -q 'id="service-area"'; do sleep 15; done
```

If `main` has moved while you were working, merge it into your branch rather than
rebasing, and read what landed — copy edits on this site are often deliberate
(the guarantee-frequency rule below came from one), so resolve in favour of
keeping both intentions rather than taking your own side wholesale.

`sitemap.xml`, `robots.txt` and `llms.txt` are maintained by hand. A new page
means adding it to all three, and `llms.txt` restates the prices and durations,
so a fact change lands there too.

**Sitemap dates and recrawls** (2026-10-07). Each `<lastmod>` is the day its
page last changed: run `python3 tools/sitemap-lastmod.py --apply` after editing
pages (session clones are shallow, so `git fetch --unshallow origin main`
first). `check-site.py` fails on a date older than its page. Once a merge is
live, run `python3 tools/indexnow.py /changed/ /pages/` (no arguments sends the
whole sitemap) so Bing, which ChatGPT search and Copilot read, recrawls them.
The 32-character `.txt` at the site root is its key: public by design, don't
delete it.

## Tracking (who clicked what, where, when)

All of it is one file, `site-stats.js`, loaded by every served page (the three
legal pages joined on 2026-11-10; `/onboard/` is only a redirect). Never add
tracking to a page: change it there.

- **What goes where.** Each visitor gets a random id in their own browser. A
  landing, every section scrolled to, every click, every form step and the
  exit go to the dashboard (`/px/e`), which shows one person's path in Grow →
  Journey and ties it to their name only when they send a form. The same
  clicks go to GA4 as `site_click` (`click_label`, `click_where`,
  `click_href`, `click_kind`) and first touches of a typing box as
  `site_field`, for totals across everyone. Clarity records sessions and
  heatmaps on its own.
- **Since 2026-11-10 (Mikey: "everything tracked, who clicked what where
  when")** a click's detail starts with where it was: `in <section>, N% down`.
  FAQ opens, dropdowns, tick boxes, the first touch of each typing box and
  taps on a photo or heading that does nothing (five a page) are recorded
  too, and the ceramic calculator sends its steps (`Ceramic quote: ...`).
- **Never what someone typed.** A typing box sends its label, once. Keep it
  that way.
- **Two labels belong to the homepage calculator:** `Quote form, step N` and
  `Saw their quote`. The dashboard starts its "saw the price and left" watch
  on them, so no other form may send a label that starts like either.
- **The dashboard's limits:** label 60 characters, detail 80, the last 250
  steps per visitor, kept 45 days, kinds `v s c f x` only (`PX_EVENT_KINDS`).
  A new kind is dropped until the worker learns it.
- **Still to do:** `site_click`'s four fields only show in GA4 reports after
  they're registered as custom dimensions (Admin → Custom definitions), which
  is Mikey's step. The privacy policy still says analytics is GA4 only and
  "never linked to your identity"; it doesn't mention Clarity or the Journey.
  Ask Mikey before rewording a legal page.
- **Test it** by serving the repo under the real hostname in Playwright (the
  tracker only sends on `mikeysdetailing.com`) and reading the batches. A
  keepalive fetch and a beacon don't show up in Playwright's request routing:
  stub `Navigator.prototype.sendBeacon` and read the blob.

## The dashboard (its own repo, its own live branch)

Mikey's texting dashboard (texts, calls, bookings, reminders, Clean Club
sign-ups) is not in this repo. It's `mikeygabmiller/twillowdashbored`, a
Cloudflare Worker live at `https://texting.mikeysdetailingsnohomish.workers.dev`.
Saved here at Mikey's request (2026-10-06), because every session that starts
in this repo had to rediscover how it goes live.

- **It isn't attached to this environment.** Add it with `add_repo` (push
  access) and clone it. The clone lands on GitHub's default branch, `main`,
  which is **stale**: about 5,000 lines of worker against 24,000+ live, with
  none of the booking, club or helper code. Never work from it or merge into it.
- **Only `claude/qqc-submission-auto-text-cspjc3` goes live.** Cloudflare deploys
  that branch and nothing else; any other branch is just a preview. A shallow
  clone has to fetch it by name:
  `git fetch --depth 60 origin +refs/heads/claude/qqc-submission-auto-text-cspjc3:refs/remotes/origin/claude/qqc-submission-auto-text-cspjc3`,
  then branch off `origin/claude/qqc-submission-auto-text-cspjc3`, open the PR
  into it, and squash merge.
- **Read its `CLAUDE.md` and `DEPLOY.md` on that branch first.** They hold the
  rules: bump `BUILD` (`src/index.js`) and `APP_BUILD` (`public/index.html`) to
  the same value, `npm ci` then `npm run test:all` (every suite, about 4
  minutes), and what to stop and ask Mikey about (anything that texts customers
  on its own, rewriting stored data, keys and billing, the deploy wiring).
- **Live means `/api/version` says so.** It has to return the build you just
  set (reachable from these sandboxes as of 2026-10-06). Then tell Mikey to
  fully close and reopen the dashboard app on his phone, or it keeps showing
  the old version.
- **The red "Workers Builds: matins" check fails on every PR there.** It's a
  different Worker (the `matins/` folder), not the dashboard, and fails the
  instant it starts. The dashboard posts no PR check; it deploys on merge.
