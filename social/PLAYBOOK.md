# Instagram + Facebook playbook

How Mikey's Mobile Detailing posts on Instagram and Facebook: what to post,
how often, what the captions sound like, what the offer is, and how to keep it
going without it eating your week.

Everything that's ready to post is in this folder:

| What | Where |
|---|---|
| The images | `posts/` (1080×1350 JPGs, Instagram's tallest shape, Facebook shows it uncropped) |
| Every caption, Instagram and Facebook versions, plus alt text | `CAPTIONS.md` |
| Profile picture and Facebook cover | `posts/profile-picture.jpg`, `posts/facebook-cover.jpg` |
| Photos with plates and house numbers blurred | `photos/` |
| The generator that makes all of the above | `tools/` (see "Making more posts" at the bottom) |

This folder is not published on the website (`_config.yml` excludes it).

---

## 1. What to expect (read this first)

A brand new page with zero followers will not fill your calendar on its own for
a while. For the first few months the page has one main job: **proof.** People
who hear about you from a neighbor, Nextdoor or Google will look you up before
they let a stranger work in their driveway. A page full of real before and
afters, real reviews and a real guy answers that question.

The things that actually reach new people, in order:

1. **Reels** (short vertical videos). Instagram shows these to people who don't
   follow you. Photos mostly reach people who already do. See section 7.
2. **Being helpful in each town's Facebook community group** when someone asks
   for a detailer. See section 9.
3. **Consistency.** Three posts a week for three months beats twenty posts in
   week one and nothing after.

---

## 2. Setting up the accounts

Do Facebook first, then Instagram, then link them. Menu names move around in
these apps; if a step doesn't match exactly, look for the nearest wording.

### Facebook Page

1. From your personal Facebook: Menu → **Pages** → **Create new Page**.
2. **Name:** `Mikey's Mobile Detailing` (exactly this, same as Google, so the
   listings match).
3. **Category:** type "detail" and pick the closest match (car detailing,
   auto detailing, or "Car Wash" if nothing closer comes up).
4. **Bio** (under 101 characters):
   > Mobile car detailing in your driveway around Snohomish County. You don't pay until you love it.
5. **Contact:** phone `(425) 600-7897`, website
   `https://mikeysdetailing.com/?utm_source=facebook&utm_medium=social&utm_campaign=page`
   (the tail on the link tells your Google Analytics the visit came from Facebook).
6. **Location:** do NOT put your home address on the page. Choose a service
   area instead and add the 12 towns (section 5, post P09 has the list).
7. **Hours:** leave them off for now. We haven't confirmed which days you work,
   and wrong hours are worse than none.
8. **Profile picture:** `posts/profile-picture.jpg`. **Cover photo:**
   `posts/facebook-cover.jpg`. The cover keeps everything in the middle, so
   phones (which crop the sides) still show the whole logo.

### Instagram

1. The account is **`@mikeysdetailing_sno`** (connected 2026-10-09; the
   images' footer and every caption use that handle).
2. Switch it to a business account: Settings → **Account type and tools** →
   **Switch to professional account** → pick the same category → **Business**.
3. **Name field:** `Mikey's Mobile Detailing` (this field is searchable, the
   username alone isn't enough).
4. **Bio** (143 of 150 characters, keep the line breaks):
   ```
   Mobile car detailing in your driveway, Snohomish County.
   300+ cars, 5.0 on Google.
   You don't pay until you love it.
   Exact price in 60 sec below
   ```
5. **Link:** `https://mikeysdetailing.com/?utm_source=instagram&utm_medium=social&utm_campaign=bio`
6. **Profile picture:** `posts/profile-picture.jpg` (just the car from the logo;
   the full logo is unreadable in a circle that small).
7. **Link Instagram to the Facebook Page** (Instagram: Settings → Accounts
   Center, or Facebook Page settings → Linked accounts → Instagram). This is
   what lets you schedule both from one place.

### Scheduling tool

**Meta Business Suite** (free, `business.facebook.com` or the Meta Business
Suite app). Once the accounts are linked you can load a whole month in one
sitting: Planner → Create post → tick both Facebook and Instagram → add the
images → paste the caption → Schedule. Turn on the option to write different
text for each platform, since the two captions differ (Instagram says "link in
bio", Facebook has the actual link and no hashtags).

The plan to make this automatic (Make.com posting from a queue, a weekly
Claude check-in, $0 a month) is `AUTOPOST-PLAN.md`. Until it's built, this is
how posts go up.

---

> **2026-12-21: section 3 is history.** Rain-Ready came off the site on
> 2026-11-25 and its post (B07) was deleted, never posted. There is no offer in
> the posts right now. A new one is Mikey's call.

## 3. The offer: the Rain-Ready Full Detail

> **Book a Full Detail by December 31, 2026 and three rain-season extras come
> free:** ceramic wax ($20), RainX on the outside glass ($10), RainX Anti-Fog
> on the inside ($30).
> Full detail from $369. In the quote on the site, picking Full Detail puts the
> three extras on at $0 by themselves; by text, they say "Rain-Ready".

This is the same offer the homepage, the door hanger and the postcard carry
(Mikey's call on 2026-09-28: polish in, carpet shampoo out, book by Dec 31;
then on 2026-10-15: anti-fog in, polish out).
A job booked by December 31 can be done as late as January 31, 2027. The
first version of this playbook (2026-09-25) had a $50 October-to-March
version with carpet shampoo and a RAIN READY code word; it was replaced by
this one on 2026-10-02 so a post can never promise something the site
doesn't. `CLAUDE.md` ("Offers and countdowns") is the source of truth.

It's bank post **B07**. It does **not** go up at launch: people who've never
heard of you don't want an offer from you yet. Post it no earlier than week 5,
after a month of tips, and never right after another ask. **Last day to post
it is December 31.** After that, delete it from anything scheduled.

### ⚠️ Confirm this before B07 goes up

This is a real promise to real customers, so it's the one thing in here that
needs your yes. What it costs you: nothing off the full detail price, extra
time on every offer car, and a little product.
The homepage already makes this promise, so the post only adds reach. If that's not OK, just never post B07. Nothing else depends
on it.

### Why this offer (the Hormozi logic)

Hormozi's rule is to make the offer so good people feel dumb saying no, **by
adding value, not cutting price.** His value equation:

> value = (the result they want × how sure they are they'll get it) ÷ (how long it takes × how much hassle it is)

| Lever | How this offer pulls it |
|---|---|
| The result they want | "My car is ready for six months of rain." A named, seasonal goal instead of "a detail." |
| How sure they are | 5.0 across 44 Google reviews, 300+ cars, and the guarantee: walk-around at the end, fix it on the spot, come back free, full refund if still not happy. |
| How long it takes | Exact price in 60 seconds, a text back in minutes, done in one visit. |
| How much hassle | You come to them. They don't have to be home. |

The rest of his checklist:

- **Bonuses, not a discount.** Knocking $60 off tells people your price was
  padded. Giving $60 of extras keeps the full detail price whole and makes it
  look like more.
- **Cheap for you to deliver, valuable to them.** All three are things you
  already carry and already sell. Each one solves a rain-season problem: a
  dull film the wax would seal in, water sitting on the paint, a windshield
  you can't see through.
- **Real scarcity:** none by number. "12 cars a week" was retired on
  2026-09-29. The site's scarcity is the live "Next opening" line, which a
  post can't carry, so posts point at the quote instead: "the quote on my
  site shows my real open times".
- **Real urgency:** December 31. Named, not a fake countdown. The window
  really ends (the homepage switches the offer off by itself at midnight going
  into January 1), so the second visit to the page doesn't make it look fake.
- **A name that says who it's for and what it gets them.** "Rain-Ready Full
  Detail" beats "Fall Special."
- **No code word any more.** The quote puts the extras on by itself and
  labels them "(free, Rain-Ready)" in the text and email you get. Social
  bookings are counted from the link tails instead (section 10).

It's also deliberately smaller than the old free exterior offer. That one gave
away a whole $160 service. This one gives away $60 of extras on your
highest-priced job.

### Honoring it

- Applies to a **Full Detail** booked by **December 31, 2026**; the job itself
  can be done as late as January 31, 2027.
- The quote already shows the three extras at $0 on a Full Detail. By text,
  "Rain-Ready" or "saw your post" is enough.
- **Someone holding an older piece** (a hanger printed before 2026-09-28, the
  shared postcard that lists carpet shampoo, or this playbook's first $50
  version if it ever got posted) gets what their piece said. Honor whichever
  they mention.
- Busy weeks: don't quietly drop an extra. If the offer gets more popular
  than your schedule can take, post that it's closed and stop posting B07.
- **After December 31, stop posting it.** For summer, the same kind of bundle
  can come back as a "Road-Trip Ready Full Detail" (bugs, tree sap, summer
  dust) if you want it; that's a new offer and needs your yes.

---

## 4. What to post: give, give, give, then ask

Hormozi's rule for content, and yours: **give so much value for free that
people feel like they owe you.** A stranger should get something useful out of
every post even if they never book. The selling happens in your bio and when
they come to you, not in the feed.

| Type | What it is | Share of posts |
|---|---|---|
| **Teach** | A tip or technique they can use in their own driveway: washing, pet hair, spills, smells, glass | Most of them |
| **Myths** | "Everyone says X. Here's what actually happens." | About one in eight |
| **Story** | Something that happened on a job, told the way you'd tell a friend. Before/afters go here, as the story of that car | One a week once you've answered the story questions |
| **Ask** | The offer, the guarantee, how booking works, reviews, the map | **At most one in four**, never two in a row |

**Every value post ends with "save this" or a question, not a quote link.**
Saves and comments are what Instagram uses to decide who else sees a post,
and a question gets people talking to you, which is where bookings start.

**The goal, in order** (decided 2026-09-25): first, **proof** for people who
already heard of you and look you up before booking. Later, reaching strangers.

**The weekly rhythm:** three posts a week, on three days you can keep (for
example Tuesday, Thursday, Sunday). Evenings tend to be when people scroll.
Once job photos are coming in, each week is:

1. **One before/after, told as a lesson**: what was wrong, what I did and in
   what order. Proof and value in the same post.
2. **One tip** (the built tip carousels cover about 8 weeks of these).
3. **One flexible**: a story, a myth, a review, or the week's ask if it's due.

Weeks 1 and 2 stay as built, since there are no new photos yet.

### How a week gets made

- **Every job:** before/after photos (section 6), into the Drive folder the
  same night.
- **Once a week** (e.g. Sunday night): tell Claude "new photos are in Drive".
  Claude builds next week's 3 posts from the photos, your story answers and the
  bank. You look them over in the Post Kit and schedule all 3 in Meta Business
  Suite. About 20 minutes.
- **Approval:** for the first month you approve every post. After that, only
  posts that make a promise (offers, prices, anything about availability).
- **Stories** (the 24-hour kind) are the exception: post them straight from
  the driveway, unplanned.

### Things posts never say

- **Days or hours.** Your schedule changes week to week. Openings posts say
  "I've got a couple of spots this week, message me", never a day.
- **Licensed or insured.** Not yet true, so it appears nowhere until it is.
- **That you bring water or power.** The customer provides both.
- **Exact per-size prices.** Use "from $369, exact price in 60 seconds". See
  the price note in section 11 before touching any price.

**Tip posts are carousels** (5 to 7 slides: a hook, one tip per slide, a
sign-off). They're the most saved format on Instagram, and they don't need a
photo, which is why the first month doesn't depend on new pictures.

### Stories: the part only you can write

I won't make up stories, and the good ones are yours anyway. Answer any of
these in the **Story questions** doc in the Mikey Social Photos Drive folder.
Talk-to-text on your phone is fine; a few rough sentences each is plenty. I
turn each answer into a post.

1. The worst car you've ever done. What was in it, and how long did it take?
2. Why did you start detailing in 2021?
3. Something you learned the hard way, a mistake you made early on.
4. A customer who surprised you.
5. The thing people apologize for most when you open their car.
6. Your favorite tool, and why it beats the one everyone buys.
7. A car that fought back: what took the longest to get out?
8. What would you check on a used car before buying it?
9. The rainiest job you've done. How did you make it work?
10. What does a normal day look like, from the first car to the last?

---

## 5. The first four weeks

Launch day: post **P01, P02 and P03 together** so the profile isn't empty,
then pin all three (on each post: ⋯ → Pin to your profile).

| Week | Post | Type | What it is |
|---|---|---|---|
| 1 | P01 📌 | Story | Meet Mikey: 300+ cars in, here's what I've learned |
| 1 | P02 📌 | Teach | How to wash your car without scratching it (7 slides) |
| 1 | P03 📌 | Teach | Back seat before/after, and the order I clean it (6 slides) |
| 2 | P04 | Teach | Why the inside of your windshield keeps fogging |
| 2 | P05 | Myths | 4 car care myths I hear every week |
| 2 | P06 | Teach | Get your car ready for a PNW winter |
| 3 | P07 | Teach | The rubber glove trick for dog hair |
| 3 | P08 | Teach | Spilled coffee on the seat? Do this first |
| 3 | P09 | Story | R8 or Odyssey, same detail |
| 4 | P10 | Teach | Bird droppings and tree sap |
| 4 | P11 | Teach | Car smells? Check these 4 places |
| 4 | P12 | **Ask** | You don't pay until you love it |

That's 11 posts that give and 1 that asks.

**Bank** (finished, for week 9 on; keep the one-ask-in-four rule): B01 recent
driveways, B02, B03, B04 and B13 reviews (no more than one every two weeks),
B06 how often to detail, B08
cargo before/after, B09 how booking works, B10 spigot and an outlet, B11 the
map of your 12 towns, B14 driveway or garage (the Pilot, in a customer's
garage).

After week 4, story answers and new job photos keep it going (section 6).

### Weeks 5 to 8 (mid-October to mid-November)

Queued 2026-10-05. Rain, leaves, mud, the clocks going back on November 1
and the first frosts. Ten give, two ask, and the asks sit six posts apart.
Four of the winter posts are in here under their own ids, because this is
when they're true.

| Week | Post | Type | What it is |
|---|---|---|---|
| 5 | W01 | Teach | Wet footwell? Check the cowl |
| 5 | P13 | Teach | Mud from the pumpkin patch: let it dry first |
| 5 | W02 | Teach | Wet leaves stain paint (tannin) |
| 6 | P14 | Teach | Wet dog in the car: towel, cover, dry it out |
| 6 | W03 | Teach | Streaky wipers (must go up **before Nov 1**) |
| 6 | B07 | **Ask** ⚠️ | The Rain-Ready Full Detail (your yes first, see section 3) |
| 7 | P15 | Teach | Dim headlights before the clocks go back |
| 7 | P16 | Teach | Sticky cup holders (Halloween week) |
| 7 | P17 | Teach | What I'd keep in the trunk, October to March |
| 8 | W04 | Myths | 4 winter car myths |
| 8 | P18 | Teach | Door frozen shut? Treat the rubber seals |
| 8 | B12 | **Ask** | Review: on time, as quoted |

If job photos come in, swap a before/after (told as a lesson) into any
week's third slot and push the bumped post into week 9.

### December 27 to January 21 (the live schedule)

Rebuilt 2026-12-21. Nothing had been approved for November, so 17 posts were
skipped; the gift card post (Dec 1) was the only one that went out. The dates
live in `tools/queue.cjs`, one before/after, one tip and one flexible a week.

| Date | Post | Type | What it is |
|---|---|---|---|
| Sun Dec 27 | W09 | Teach | Back from the pass |
| Tue Dec 29 | N01 | Before/after | Mold on the steering wheel |
| Thu Dec 31 | P18 | Teach | Frozen door seals |
| Sun Jan 3 | W08 | **Ask** | Spigot shut off for winter |
| Tue Jan 5 | P07 | Teach | Dog hair and the rubber glove |
| Thu Jan 7 | N02 | Before/after | RAV4 cargo mat |
| Sun Jan 10 | W04 | Myths | 4 winter car myths |
| Tue Jan 12 | P11 | Teach | Find the smell |
| Thu Jan 14 | B15 | **Ask** | Google review: clear on process and pricing |
| Sun Jan 17 | P14 | Teach | Wet dog |
| Tue Jan 19 | N03 | Before/after | Kid row floor mat |
| Thu Jan 21 | P08 | Teach | Spilled coffee |

Ready after that: P05, P09, P17, W05, W07, B06. P10 (bird droppings, sap) waits
for spring. **Review posts are Google reviews only, word for word from
`/reviews/`:** the card carries five stars and the Google count. B05 (not on
Google) and B12 (Matt K., a customer, not Google) were deleted for that.

### Winter posts (October to December)

Nine more, built 2026-10-02. W01 to W04 went into weeks 5 to 8 above on
2026-10-05; W05 to W09 are in `CAPTIONS.md` under "Winter", for week 9 on.
Post them in order, mixed in with before/afters as job photos come in, and
the asks never sit next to each other.

| Order | Post | Type | What it is | When |
|---|---|---|---|---|
| 1 | W01 | Teach | Wet footwell? Check the cowl (needles clog the drains) | October |
| 2 | W02 | Teach | Wet leaves stain paint (tannin) | October |
| 3 | W03 | Teach | Streaky wipers: it's usually the glass | **before Nov 1**, when the clocks go back |
| 4 | W04 | Myths | 4 winter car myths (hot water can crack a windshield) | November |
| 5 | W05 | Teach | The crumb cave under the car seat (straps: read the manual) | November |
| 6 | W06 | **Ask** ⚠️ | Gift cards: "Somebody's getting a clean car." | **your yes first**, then late Nov or early Dec |
| 7 | W07 | Teach | Selling it? Clean it before the photos | December |
| 8 | W08 | Ask | If your spigot is shut off for winter, turn it on the day of the job | December |
| 9 | W09 | Teach | Back from the pass? Rinse underneath | once the passes have snow |

**W06 sells something**, so it waits for your yes like B07. It's face value
(no discount, so it isn't an offer), it never expires and has no fees
(Washington law), and the dashboard does the rest: Work → Get Paid → Gift
cards makes the card and its number. The printed version is
`print/gift-card/`.

### Posting checklist, every post

1. Images in the order listed in `CAPTIONS.md` (carousels: split first).
2. The right caption for the platform (Instagram or Facebook version).
3. Alt text on Instagram: Advanced settings → Accessibility → Write alt text.
   It's in `CAPTIONS.md` under each post.
4. Once a week, put the same post on your **Google Business Profile** too (it's
   in the growth plan already). Google crops post images to a wider shape, so
   use the plain photo there rather than the graphic, and drop the hashtags.
5. Reply to every comment and message the same day. Comments are free reach,
   and a question in a DM is a customer asking for a quote: send them the
   link.

---

## 6. Photos on the job (the thing that keeps this going)

The site's photos are small (680 pixels wide) and only two of them are true
before/afters. The originals on your phone are several times bigger and
sharper. Every job is a chance to refill the bank.

**The before/after routine, about 60 seconds per car:**

1. Shoot the **before** before you touch anything.
2. Hold the phone **vertical**. That's the shape the posts use.
3. Same four spots every car: driver footwell, back seat, cargo area, the
   outside from the front corner.
4. For each spot, notice where you're standing and what's in the corner of the
   frame (a door edge, a seat belt). Stand in the same place, same zoom, for
   the **after**. Matching angles is what makes a before/after hit.
5. Wipe the lens. Avoid shooting straight into the sun (the back seat "after"
   on the site is washed out on one side for that reason).

**Privacy rules (you agreed to these):**

- No readable license plates. Shoot at an angle or I'll blur them.
- No house numbers, street signs or anything that says whose house it is.
- No customer faces, no names, no kids' names on car seats or bags.
- **Ask first:** "Mind if I post before and after pics of the car? No plate,
  no address, no names." Only post if they say yes.

**Getting them to me:** add them to the shared Google Photos album **Car
photos** (Mikey, 2026-10-09). In the Google Photos app: press and hold the first
photo, drag across the rest, tap **Add to**, then **Album**, then **Car
photos**. Every photo in that album is cleared for posting, so only add cars
whose owners said yes. The weekly job pulls new ones, blurs them and uses them.
Optional, and it makes better captions: a one-line note per car in the Claude
chat (the album page doesn't pass photo descriptions along), like:

```
2019 MDX - Lake Stevens - full interior - cereal ground into leather
```

The car, town, service and what was wrong is everything a caption needs, and it
means nothing gets made up.

---

## 7. Reels (short videos)

No talking needed. Vertical, 5 to 15 seconds, text on screen, no plates or
house numbers. Ideas that work for detailing:

1. The extractor pulling dirty water off a seat or carpet.
2. A before/after transition: film the before, then the after from the exact
   same spot, and cut between them.
3. Pet hair coming up with a rubber brush.
4. Water beading on fresh wax when you mist it with the hose.
5. Wiping a door jamb: the dirty towel is the payoff.
6. A slow 10 second walk-around of the finished car.

Film a couple per week while you work. Reels usually reach far more new
people than photo posts do, because Instagram shows them to non-followers.

---

## 8. Caption rules

Same voice as the website, because it's the same guy:

- **First person.** "I come to you", never "we".
- **Say what happens in the driveway**, not how the customer will feel.
- **Concrete beats hype.** "Crumbs ground into every seam" beats "showroom
  shine". No "seamless", "elevate", "transform", "jaw-dropping".
- **No em dashes.** Full stops, commas, colons or brackets instead.
- **Only claim what the photo shows.** If you don't know which service a car
  got, describe what the service covers, not what was done to that car.
- **The shape:** a first line that makes sense on its own (Instagram cuts the
  rest behind "more"), two to four short lines of what happened, one fact
  (price range, pay after, 60 second quote, book your time right in the quote), then the call to
  action. Instagram: "link in bio". Facebook: the actual link.
- **Hashtags:** 3 to 5 on Instagram, mostly local (#snohomishcounty,
  #lakestevens, #everettwa, #monroewa, #millcreekwa, #bothellwa,
  #marysvillewa) plus one or two trade tags (#mobiledetailing,
  #cardetailing). None on Facebook.

**Facts:** only from the table in the repo's `CLAUDE.md`. Two are **not
confirmed** and stay out of every post until you say otherwise: **which days
you work** and **whether you're licensed and insured.**

---

## 9. Beyond your own page

- **Each town's Facebook community group** (search "Lake Stevens community",
  "Everett community", and so on). Read the rules first: many ban business
  posts but allow replies. When someone asks "anyone know a good detailer?",
  answer as yourself, briefly, with the quote link. Don't paste the same ad
  into every group. That gets you removed and remembered for the wrong reason.
- **Nextdoor:** claim the free business page (it exists but is unclaimed,
  `outreach/DIRECTORIES.md`). Same rule: answer, don't advertise. Since
  August 19, 2026 Nextdoor requires anything that promotes a business,
  replies included, to come from the **Business Page**, not your personal
  account; a personal-account answer gets flagged and shown to fewer people.
- **Ask happy customers to tag you** when they post their car. A customer's
  post reaches people who trust them.

---

## 10. Keeping score (once a month, 10 minutes)

- **Bookings from social:** quotes whose visit came from `instagram` or
  `facebook` (the link tails in the bios), plus texts that say they saw a
  post.
- **Site visits from social:** Google Analytics → Reports → Acquisition →
  Traffic acquisition, look for `instagram` and `facebook` as the source
  (that's what the link tails in the bios are for).
- **Which posts worked:** in Instagram's insights, look at **saves, shares
  and DMs**, not likes. Make more of whatever type got those.

---

## 11. What's still open

- [ ] Your yes (or no) on selling gift cards before W06 goes up.
- [ ] Answers in the Story questions doc, whenever you have ten minutes.
- [ ] **Get insured**: general liability plus garagekeepers ("care, custody
      and control") coverage, from an agent who insures mobile detailers. Check
      WA business licensing with the Department of Revenue. Then tell Claude,
      and it becomes a trust line in the bio, a post and the site.
- [x] **Price mismatch, fixed 2026-09-27 with the price raise.** The
      calculator, the homepage chooser and every page now use one book:
      $199 / $249 / $369, +$40 SUV or pickup, +$80 van or 3-row. See
      `PRICING.md` at the repo root. Posts still say "from $369", not per-size.
- [ ] **Site says 7 days, 8am to 8pm** (schema and terms page). Mikey's
      schedule changes week to week; should read "by appointment". On hold
      until he says to change it.
- [ ] Which days you work, and licensed/insured: both stay out until confirmed.
- [ ] New photos into the Drive folder, whenever you can.
- [x] The Honda Pilot photo is a customer's garage (confirmed). It stays on
      the site and is bank post B14.

---

## Making more posts (for whoever works on this next, Claude included)

Every post lives in `tools/posts.cjs`: what the image says, the Instagram
caption, and the alt text. The Facebook caption is built from the Instagram
one. Change the copy there, never in `CAPTIONS.md`, which gets rewritten.

```sh
cd social/tools
npm install          # once: sharp + playwright (uses the preinstalled Chromium)
npm run photos       # only when photos changed: re-blurs into social/photos/
npm run render       # all posts, or: node render.cjs P07 B02
```

- **New photo:** add it to `PHOTOS` in `tools/prep-photos.cjs` with blur boxes
  for any plate or house number, run `npm run photos`, and **look at the
  output.** The boxes are drawn by eye.
- **New post:** copy the nearest existing entry in `posts.cjs` and reuse one of
  its templates (`statement`, `split`, `slide`, `fit`, `photocard`, `duo`,
  `grid`, `review`, `offer`, `steps`, `map`). The renderer warns when text
  overflows its box. Look at every image before calling it done.
- **Small photos:** the site's gallery shots are 680px wide. Templates show
  them at or below about 1.4× that; put a small photo in `duo` or `grid`
  (where it's shrunk), never stretched full width.
- **The map** is built from `tools/service-area-map.svg`, with the "ask me"
  towns taken off. Lynnwood and Edmonds are not served and must not appear
  as if they were.
