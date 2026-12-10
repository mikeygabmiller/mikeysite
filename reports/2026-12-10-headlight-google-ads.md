# Headlight restoration: Google Ads search campaign (2026-12-10)

Mikey's call, 2026-12-10: run a Google search campaign for headlight
restoration only, set up so it doesn't pay for do-it-yourselfers. Background:
winter quarter classes until 2 PM Mon to Wed, and detailing is too draining
alongside school, so short fixed-price jobs like headlights fill those days.

**Built and live 2026-12-10** through Windsor's Google Ads connection (Mikey
connected it that day), with Mikey's yes to each spend step. Account
862-091-0274, campaign `Headlights - Search - 2026` id **24617158757**, ad
group `Headlight restoration` id 202928285019, ad 834234804181. Started at
once (Mikey: "push play"), not on Jan 2.

- **No call button** (Mikey, 2026-12-10: "I don't really want to be called"):
  every click goes to the site. The call asset was removed from the campaign;
  the account has none of its own. Google's automated call assets can only be
  turned off in the Google Ads UI (Mikey's step).
- **Its own sitelinks, callouts and snippet** so the account-wide ones don't
  show on it: "Text Me a Photo" (the page's form, tagged google), "Read My
  Google Reviews" (`/reviews/`), callouts "Pay After You See Them", "Done in
  Your Driveway", "No Travel Fee", "5.0 Stars on Google", and "Service
  catalog: Sanding, Polishing, UV Seal".
- **The account-wide extras are broken** and still show on the detailing
  campaign: four GBP sitelinks (GBP has a call button), "Priceing" and
  "Before/After photos" to `mikeysdetailingservice.com`, which doesn't load,
  "Afforable" in the snippet and the callout "Book Fast – Fills Quickly" (a
  retired scarcity claim). Left alone until Mikey says to fix them.
- **The headlight page still has "Call (425) 600-7897" buttons.** Mikey:
  don't remove anything from the site for now.

## What to expect (read before judging it)

- **Low volume in winter.** Washington search interest for "headlight
  restoration" runs Dec 35, Jan 30, Feb 90, Mar 172, Apr 219 (yearly average
  100, Google Trends, `reports/2026-10-27-rnd-money-map.md` section 5). Expect
  little spend and few leads in January; February to April is the real test.
- **Thin margin at $129.** The detailing campaign cost $58.57 per real lead
  (`reports/2026-10-15-google-ads.md`). At that cost and half of leads booking,
  a job costs about $117 in ads. It pays only if clicks are cheaper here
  (fewer bidders) or more leads book.

## Campaign settings

| Setting | Value | Why |
|---|---|---|
| Name | `Headlights - Search - 2026` | |
| Goal | Leads, or "without a goal" | |
| Type | **Search** | |
| Networks | **Search only.** Untick Search Partners and Display | Display and partners bring cheap junk clicks |
| Locations | Snohomish, Monroe, Lake Stevens, Everett, Duvall, Bothell, Mill Creek (as cities) | Same 7 as the detailing ads (CLAUDE.md facts table). Never a radius around his address |
| Location option | **Presence: people in or regularly in** your locations | Not "interested in" |
| Language | English | |
| Budget | **$8 a day** | At most about $240 a month, less in January because searches are few |
| Bidding | **Maximize clicks, max CPC limit $3.50** | No headlight conversion history yet for Maximize conversions to learn from |
| Ad schedule | All day | The form works at night; he texts back |
| Dates | Live since 2026-12-10. Pause Dec 23 to Jan 2 if he wants (holidays off) | A lead he can't book goes cold |
| Auto-apply recommendations | **Off** | Google's auto-applied changes broke the detailing campaign in October |

## Keywords (one ad group, `Headlight restoration`)

Phrase and exact only. No broad match: broad match is how "how to restore
headlights" gets in.

```
[headlight restoration]
"headlight restoration near me"
[headlight restoration service]
"mobile headlight restoration"
"headlight restoration snohomish"
"headlight restoration everett"
"headlight restoration lake stevens"
"headlight restoration monroe"
"headlight restoration bothell"
"headlight restoration mill creek"
"headlight restoration cost"
"headlight restoration price"
[headlight cleaning service]
"foggy headlight restoration"
"yellow headlight restoration"
```

## Negative keywords (campaign level, phrase match)

Do-it-yourself and product searches:

```
kit
kits
diy
how to
how do
yourself
at home
toothpaste
wd40
wd 40
baking soda
vinegar
bug spray
sandpaper
cream
wipes
spray
3m
sylvania
meguiars
mothers
turtle wax
cerakote
chemical guys
amazon
walmart
autozone
oreilly
o reilly
napa
home depot
harbor freight
best
review
reviews
youtube
video
tutorial
reddit
```

Wrong job or not a customer:

```
bulb
bulbs
replacement
replace
led
hid
housing
assembly
aftermarket
tint
film
ppf
wrap
job
jobs
career
training
course
certification
supplies
wholesale
free
```

**Check the search terms every week** (Insights and reports → Search terms)
and add anything that isn't a buyer as a negative.

## Ad (responsive search ad)

Final URL: `https://mikeysdetailing.com/headlights/?utm_source=google&utm_campaign=headlights`

The page writes the source into the lead's notes, so the dashboard shows
"Headlight page (google)" for these leads, separate from Meta's.

Headlines (all 30 characters or under):

```
Headlight Restoration $129
Both Headlights for $129
Done in Your Driveway
Foggy Headlights Restored
Yellow Headlights Restored
Sanded, Polished, UV Sealed
You Pay After You See Them
5.0 Stars on Google
Text Me a Photo First
Mikey's Headlight Restoration
Clear Headlights Again
I Come to You
Snohomish, Everett & Nearby
Not a $20 Kit Job
No Travel Fee
```

Pin "Headlight Restoration $129" to position 1. "$129" in the first line
filters out people hoping for $20.

Descriptions (all 90 characters or under):

```
Yellow, foggy headlights sanded, polished and UV sealed in your driveway. $129 for both.
Text me a photo first and I'll tell you if yours are worth doing. You pay after.
I come to you in Snohomish, Everett, Lake Stevens, Monroe and nearby. No travel fee.
Not a kit job. Done at your house, both headlights, one price: $129.
```

Every line is backed by `PRICING.md` (headlights $129), the facts table (pay
after, 5.0 on Google, no travel fee) or the headlight page. No em dashes.

**No call asset** (see above). If one is ever added: (425) 600-7897, never any of the old numbers in the facts table.

## Tracking

- The dashboard tags each lead `Headlight page (google)`.
- The page fires a GA4 event `headlight_lead`. If GA4 is linked to Ads, import
  it as a conversion (Goals → Conversions → Import → GA4). Optional: judge by
  the dashboard anyway.
- Keep one line per lead, same as the Meta plan: name, source, sent a photo,
  booked, done, price.

## When to keep it, when to stop

| After | Keep going | Stop or fix |
|---|---|---|
| $50 spent | Search terms are buyers ("near me", towns, "service") | Mostly DIY terms: add negatives before spending more |
| $150 spent | 2+ leads | 0 leads: check the search terms and the page before adding money |
| End of March | Ads cost $60 or less per **booked** job | More than about $60 per booked job: pause it |

If it works in March and April, raise the budget then: that's when searches
peak.
