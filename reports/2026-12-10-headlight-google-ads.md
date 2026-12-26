# Headlight restoration: Google Ads search campaign (2026-12-10)

## Check-in, 2026-12-26 (Dec 10 to 25)

**144 impressions, 14 clicks, $47.10, no leads.** All 20 text threads with
activity since Dec 9 and the dashboard's saved quotes were read: nobody
mentions headlights and nothing is tagged "Headlight page (google)" (the only
headlight entry is a test from Dec 7). A caller who never said so can't be
ruled out. 14 clicks is too few to judge the page or the price. It's about $3
short of the $50 checkpoint, which asks one thing: are the searches buyers?

**Searches: mixed.** Google named the search for 5 of the 14 clicks:

| Search | Clicks | Cost | Buyer? |
|---|---|---|---|
| headlight restoration | 1 | $2.85 | yes |
| auto headlight restoration | 1 | $3.45 | yes |
| headlight cleaner | 1 | $3.49 | no, a product |
| q4 headlight cleaner | 1 | $3.50 | no, a product |
| car headlight cleaners | 1 | $3.47 | no, a product |
| (Google doesn't say) | 9 | $30.34 | unknown |

Shown but not clicked, and worth having: "headlight restoration near me",
"headlight restoration cost", "professional headlight restoration".

**Negatives: 99 now, all read back from the account.** The 61 from launch,
`acetone` (Dec 13), `cleaner`, `vapor`, `defogger`, `wet sanding` (Dec 20), and
33 more by Dec 26, all phrase match:

```
cleaners, defoggers, vapors, vaporizer, vapour, ec 400, ec400, q4, steamer,
chloroform, fluid, liquid, cleaning solution, restoration solution,
polishing machine, restoration machine, homemade, home remedy, home remedies,
ingredients, hack, hacks, rain x, rainx, meguiar's, mcguires, advance auto,
ebay, costco, temu, instructions, products, product
```

A negative doesn't cover its own plural: `cleaner` was already on when "car
headlight cleaners" cost $3.47 on Dec 23. Add both forms every time. The new
33 were run against about 300 buyer searches (near me, each town, cost,
service, repair, polishing) and block none. One from launch does: **`best`
blocks "best headlight restoration near me"**. Left for Mikey.

**What the visitors did** (dashboard Journey, which only goes back to Dec 23):

- One read the page for 2 and a half minutes on the evening of Dec 22, came
  back the next morning, got to the form, picked Everett and left. Closest to a
  lead so far.
- One left in 2 seconds.
- One landed on the **homepage**, not this page (next point).

**A paid click went to the wrong page.** The account-wide sitelink "instant
quote" (`http://mikeysdetailing.com/#booking`, asset 296830722943) shows on
this campaign and took a $3.47 click on Dec 23. That's the detailing
calculator, which doesn't do headlights. Giving the campaign its own sitelinks
didn't keep the account's off. Fixing it changes the ads: Mikey's call.

**Page test** (iPhone 13, iPhone SE, Pixel 5, 360px and laptop, every send
faked). It loads in about a second, nothing runs off the side, the form checks
the number, still counts as sent if one of its two routes fails, and says so
if both do. Three bugs, fixed 2026-12-26:

1. **A form lead never reached Google Ads.** `site-stats.js` passed on only the
   homepage calculator's event, so the 0 conversions was partly blind. A sent
   form now counts under "Submit lead form". Call and text taps already
   counted ("Site tap-to-call"): 0 of those came from this campaign.
2. **"You're all set" was off the top of a phone screen** after sending, so
   they saw the FAQ instead. It now scrolls to the middle.
3. **The hidden spam trap was named `company`,** a box a phone's autofill may
   fill in. If it did, the page said "all set" and sent nothing. Renamed. No
   sign it ever happened.

Also worth knowing: the page's "Next opening" read Sat, Jan 9 on Dec 25, two
weeks out. That may cost some leads, and it's honest.

## How it was built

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
- **Its own sitelinks, callouts and snippet**, meant to keep the account-wide
  ones off it (they still show, see the check-in): "Text Me a Photo" (the page's form, tagged google), "Read My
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
- The page fires a GA4 event `headlight_lead`, and since 2026-12-26
  `site-stats.js` sends it on to Ads as "Submit lead form". **Don't also import
  the GA4 event into Ads:** every lead would count twice.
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
