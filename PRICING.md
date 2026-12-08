# Pricing

The one place that says what Mikey charges, why, and how to change it without
leaving an old number somewhere a customer can find it. Not served
(`_config.yml` excludes it).

## The price book (since 2026-09-27)

| Service | Sedan / compact | SUV / pickup | Van / 3-row |
|---|---|---|---|
| Exterior Detail | **$199** | $239 | $279 |
| Interior Detail | **$249** | $289 | $329 |
| Full Detail | **$369** | $409 | $449 |

A quote is **base + size step + condition + add-ons**:

- **Size step:** +$0 sedan, **+$40** SUV or pickup, **+$80** van or 3-row.
  These are the calculator's own three buttons ("SUV / Truck: crossover /
  pickup" and "Van / XL: minivan / 3-row"), so the pages use the same split.
- **Condition:** +$0 Pretty Clean, +$30 Needs Work, +$60 War Zone.
- **Add-ons:** carpet shampoo $20, exterior polish $30, ceramic wax $20,
  RainX $10, RainX Anti-Fog $30 (inside glass; added 2026-10-15).

The published ranges ($199–$279, $249–$329, $369–$449) are base plus size
only. Condition and add-ons sit on top, which is why the pages say "depending
on vehicle size and condition". Full Detail is $79 less than booking Interior
and Exterior separately, and the calculator says so.

### Where the numbers live

| Place | What |
|---|---|
| `index.html`, `var PRICE` and the `data-role="vehicle"` buttons | the quote calculator, the thing that actually quotes |
| `index.html`, `#allservices` `SVC` / `SIZE` | the "what do you need?" chooser's ballpark |
| `index.html`, `#rain-ready` | the Rain-Ready value stack ($249 + $199 + $20 wax + $10 RainX + $30 anti-fog = $508, from $369), live until December 31, 2026 |
| every page's JSON-LD | `priceRange`, the `#business` OfferCatalog, per-page `Service` offers |
| every page's visible copy | pills, FAQ answers (and their JSON-LD twins), meta descriptions |
| `llms.txt` | what AI assistants quote |
| `tools/check-site.py`, `PRICE_BOOK` | the gate that checks all of the above |
| `tools/build-entity-graph.py` | the schema generator, kept in step so a rerun can't bring old prices back |
| `social/tools/posts.cjs`, `render.cjs` | posts (they say "from $369", never per-size) |
| `print/tools/build-door-hanger.cjs`, `build-postcard.cjs` | print pieces |
| `outreach/FLEET-EMAILS.md` | fleet emails and the fleet-price floor math |
| dashboard repo: `src/index.js` `BOOK_FACTS`, and the fallback `CONFIG` in `public/book.html` | the dashboard's own booking page, where referral links land. Bookings → Settings shows a "doesn't match your website" card until Mikey taps Match the website |
| dashboard repo: `src/index.js` `defaultPlaybook()` (services, FAQs, worked quotes) | what the AI drafts quotes and replies from. It sat at $200 / $130 / $260 until 2026-11-03. After changing it, bump `PLAYBOOK_SEED_VERSION` so the stored copy updates, and check the stored copy wasn't edited by hand first |
| `onbored/index.html`, `PRICE` / `CLUB` / `RR` | the call page Mikey walks people through on the phone. Display only, but it shows the book, so it changes with it |
| dashboard repo: `src/index.js` `CLUB` and `clubTerms()` | the Clean Club join offer: what a sign-up is actually priced at, and the terms they sign. The worker prices off `BOOK_FACTS`, so the $270 off follows a Full Detail price change on its own |
| dashboard repo: `defaultPlaybook()` in `src/index.js`, and the saved one in the dashboard's ☰ menu → "AI training · playbook" | what the texting AI drafts replies from (and autopilot sends). On 2026-10-06 the default on the live branch still said Interior $200 (and $160 in one answer), Exterior $130, Full $260, "3–4 hours", Sultan and "about 30 seconds". `outreach/DASHBOARD-PLAYBOOK.md` is the paste-ready replacement; a price change lands there too |

## Why the prices went up (2026-09-27)

Mikey's call: he's booking more than he can clean and is about to spend real
money on advertising. The goal is **fewer cars, each paying more**, not more
cars.

- The average job went up about 23%. At that, he could lose 1 booking in 5
  and still earn the same for fewer hours. Since the week was already full,
  he's more likely to lose none and just fill the slots with people happy to
  pay it.
- Prices went up **before** the ads and the postcard, so nobody is paid for
  at the old price and then sees a new one when they come back.
- An ad that costs $50 per booked job was 17% of a $299 detail and is 14% of
  a $369 one.

The same change fixed a mismatch that had been on hold since 2026-09-25: the
calculator charged +$20 / +$40 for size while the pages promised +$40 / +$80,
and the homepage chooser quoted a $130 / $160 / $260 ballpark, below even
the old prices. A truck owner read "$379" on a city page and got $319 from the
calculator. Now all three agree.

**When to look again:** if the week is still full most weeks three months
after the ads start, that's the signal for the next raise. If it drops below
about 8 cars a week, don't cut prices; look at the ads and the quote-to-book
rate first.

## Old prices that are still honored

A customer holding something with an old price on it gets that price:

- **Door hangers printed before 2026-09-27** say "Full detail from $299" and
  the old from-prices. Honor them through **December 31, 2026**, the end of
  the Rain-Ready window already printed on them. The print files in
  `print/door-hanger/print-files/` are rebuilt at the new prices, so any new
  order is right.
- **Quotes texted before 2026-09-27.** The auto-text says "That price is held
  for 30 days", so honor it until 30 days after the text (the last ones run
  out about October 27).
- **Rain-Ready post (B07).** If it went up saying "from $299" before the
  re-render, honor $299 for anyone who books from it, through its window.

## Magazine-only coupon

- **Hometown Values, Lake Stevens holiday issue** (mails Nov 17 to 19, 2026;
  Mikey, 2026-10-21): **$69 off a Full Detail**, so **$300 sedan / $340 SUV or
  pickup / $380 van or 3-row**, booked by **December 31, 2026**, for anyone
  who mentions Hometown Values or books from the ad's QR
  (`utm_source=hometownvalues`, which the dashboard's journey shows).
  Condition still rides on top. It replaces the Rain-Ready extras for those
  customers; it doesn't stack with them. The site, Google and the hangers stay
  at the price book: the calculator quotes $369, so Mikey takes the $69 off
  when he confirms. Not a price change: nothing in `PRICE_BOOK` moves.

## The $50 weekend deal (website only)

- **$50 off any detail quoted in the homepage calculator** from Sat Oct 24
  until midnight Pacific going into Mon Oct 26, 2026 (Mikey, 2026-10-24: "live
  at least for today"). Taken off automatically: the price screen shows the
  full price struck through, "$50 off applied", and a "$50 off" line, and the
  text, email and booking all carry the lower number plus "$50 off, online deal
  (ends Oct 25)" in the items. It stacks with the Rain-Ready extras. A quote
  saved before the end is held 30 days like any other, so honor it at the price
  it says. Not a price change: `PRICE_BOOK` doesn't move. It ended on time,
  and the code came out of `index.html` on 2026-10-27.

## Gift card bonus (Mikey, 2026-11-23 to 25)

Live on the homepage (`#gift-cards`) from 2026-11-25 until midnight Pacific
going into December 25, 2026. It replaced Rain-Ready on the site.

| Gift card bought | Price | Bonus card for the buyer |
|---|---|---|
| Exterior Detail | $199 | $40 |
| Interior Detail | $249 | $50 |
| Full Detail | $369 | $75 |

- Card prices are a sedan's. Bigger car: +$40 / +$80, paid on the day or put on the card.
- One bonus per gift card bought by December 24, 2026. A card over $369 gets the $75 bonus.
- **The bonus card never expires and has no fees,** same as the gift card. Washington's
  RCW 19.240.020 bars an expiration date on a gift certificate, and a free bonus card
  very likely counts as one (the only exception is an awards or loyalty program, which
  is a lawyer's question). Mikey picked never-expiring on 2026-11-25 over a dated coupon.
- Sold by text, paid by Venmo, Zelle, cash or check. Both cards are made in the dashboard
  (Gift cards); the bonus card is a second card in the buyer's name for the bonus amount.
- Not a price change: the price book doesn't move.

**Rain-Ready after 2026-11-25.** Off the site, but still honored through its own
terms (booked by Dec 31, 2026, done by Jan 31, 2027) for anyone holding a piece
that printed it: door hangers, postcards (his and the shared one), Treat Street
cards, and the GBP offer posts 2 and 8. The calculator still applies it on its
own for visits from those QR codes (`RR_PRINT`); anyone else who mentions it gets it too.

## Headlight restoration (Mikey, 2026-12-08)

**$129 for both headlights**, any car, on its own trip, and **$89 added to
an Exterior, Interior or Full Detail** on the same visit. Wet-sand, polish,
UV seal. Mikey said "make live" to `/headlights/` with these prices on it on
2026-12-08. Proposed from a guessed 1 to 1.5 hours a pair and about $15 of
product, not from a local price check: retime after his first few pairs.

- So far it's only on `/headlights/`, the noindex page for the Meta ads test
  (`reports/2026-12-08-headlight-meta-ads-plan.md`). The blog post still says
  "text me a photo", and it isn't in the quote calculator, `llms.txt`, GBP or
  the directories. Those wait for the test's result.
- Fog inside the lens, cracks or chips: replace, not restore. He sees a photo
  before he quotes, so the page price is for lenses that are worth doing.

## The other price lists

Decided by Mikey on 2026-09-27 unless marked open:

- **Paint correction: from $400.** 1-Step $400+, 2-Step $650+, Multi-Stage
  $900+ (up to about $1,200), quoted per car. The Snohomish, Lake Stevens and
  Mill Creek pages used to sell a "Polish" tier at $300+ with different
  tiers; they now match `paint-correction-snohomish-county/`. Worth knowing: a
  one-step takes 6–8 hours, so $400 earns $50–$67 an hour, less than a Full
  Detail. That's the next number to look at.
- **Clean Club join, on the call page (Mikey, 2026-10-04).** Joining makes the
  first visit a Full Detail at $270 off the book: $99 for a clean sedan, $139
  SUV or pickup, $179 van or 3-row, condition on top. Then $125 a visit every
  4 or 8 weeks. They keep their next 3 club visits or pay back $90 for each
  one skipped, $270 at most, on a card saved with Stripe; nothing is owed
  before the first visit. It launched on 2026-10-03 at $150 off, keep 2, $75
  each, and those sign-ups keep that deal. Sold on the phone only, never
  published.
  - The payback is what makes $99 safe: someone who leaves after the first
    visit pays $99 + $270 = $369, the full price. What it doesn't cover is
    time. A $99 first visit is still a 3 to 5 hour Full Detail (plus the
    Rain-Ready wax, RainX and anti-fog through Dec 31) in one of his ~7 weekly
    slots, so the cost of a busy sign-up week is slots, not money.
  - Each club visit also takes a slot at $125, the cheapest one there is (see
    the next line). Past a handful of members, the calendar needs to fit two
    or three club visits into one afternoon.
- **Clean Club: $125 a visit, kept.** Members were promised a locked price,
  and recurring visits are guaranteed income. It is now 63% of an exterior
  detail (was 78%), so it's the cheapest slot on the calendar; if the week is
  still over-full after the raise, this is where to look.
- **Interior packages** on the Lake Stevens and Mill Creek interior pages:
  Refresh $249+, Standard $289+, **Deep Clean $399+** (set above a sedan Full
  Detail on purpose: it's the heaviest interior job). The **truck page**:
  Exterior $239+, Interior $289+, Full $409+ (the SUV / pickup tier).
- **Open: ceramic coating, from $500.** Tiered and quoted per car. Probably
  low for a 5.0-rated detailer; set it once the hours and product cost per
  tier are written down.
- **Pet hair removal:** $50–$80 as an add-on, $120–$220 on its own. Unchanged.
- **Mobile auto maintenance** ($59–$149) is a separate price list. Unchanged.

## Outside the repo (Mikey does these)

The site can't change these, and AI search drops a business whose prices
disagree across sources:

- [ ] Google Business Profile: every service's price
- [ ] Facebook page services and any pinned post with a price
- [ ] Yelp, Nextdoor, or any directory listing that shows a price
- [ ] Saved text replies or templates on the phone
- [ ] Anything already ordered at the printer with the old prices

## Changing prices next time

1. Decide the book: base prices, size step, and whether condition moves.
2. Change `PRICE_BOOK` / `SIZE_STEPS` in `tools/check-site.py`, and add every
   price that is going away to `RETIRED`. Run it: it now fails everywhere the
   old prices are, which is the to-do list.
3. Change the calculator (`var PRICE`, the vehicle `data-value`s, the service
   cards' `data-value`s, the "Save $X" line), the `#allservices` chooser, then
   every page, `llms.txt`, and `tools/build-entity-graph.py`.
4. Change the facts table in `CLAUDE.md` and the book at the top of this file.
5. `npm run render` in `social/tools`; `npm run hanger`, `OFFER=0 npm run
   hanger` and `npm run postcard` in `print/tools`. Look at the previews.
6. Update `outreach/FLEET-EMAILS.md`, including the per-hour floor math.
7. `python3 tools/check-site.py` passes (apart from the known `polish-test/`
   pair), merge, and confirm the live site shows the new numbers.
8. Write down here what is honored at the old price and until when.
9. Do the "outside the repo" list the same day.
10. In the dashboard repo: change `BOOK_FACTS` in `src/index.js` and the
    fallback `CONFIG` in `public/book.html`, ship it, then open Bookings →
    Settings and tap **Match the website**. Until that tap, the booking page
    (where referral links land) keeps quoting the old prices.

## History

| Date | Exterior | Interior | Full | Size step | Why |
|---|---|---|---|---|---|
| to 2026-09-27 | $160–$240 | $200–$280 | $299–$379 | pages +$40/+$80, calculator +$20/+$40 | launch prices |
| 2026-09-27 | $199–$279 | $249–$329 | $369–$449 | +$40/+$80 everywhere | booked full, going all in on ads |
| 2026-09-27 | same | same | same | same | paint correction unified at from $400; Deep Clean to $399+; Clean Club kept at $125 |
| 2026-10-02 | same | same | same | same | found the dashboard's booking page (referral links land there) still on the launch prices; it now has a facts check and a Match the website button |
| 2026-10-03 | same | same | same | same | Clean Club join offer on the call page: first Full Detail $150 off, keep 2 club visits or pay back $75 each |
| 2026-10-04 | same | same | same | same | Clean Club join raised to $270 off ($99 clean sedan), keep 3 club visits or pay back $90 each; earlier sign-ups keep theirs |
