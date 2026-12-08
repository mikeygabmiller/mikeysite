# The standalone headlight page: what it's built on

2026-12-08. Mikey: "completely standalone page ... do not be limited by any
other rules or brand requirements ... just focus on what's high converting."
The page is `/headlights/`, the landing page for the Meta ads test
(`reports/2026-12-08-headlight-meta-ads-plan.md`).

## What changed and why

| Choice | Why |
|---|---|
| Own brand: **Mikey's Headlight Restoration**, white and sky blue with one strong blue for buttons (Mikey didn't like the first, black version), Barlow type (drawn from highway signs) | Headlights are about light and night driving. The red/black detailing look says "car wash". "Mikey's" stays in the name so it matches the Facebook Page the ad runs from. |
| No site menu, no shared footer | A landing page with one goal converts better than one with exits. The header carries only the brand and a Text/Call button. |
| Before and after in the first screen (above the headline on phones) | It's the whole sale for this service. Today it's an AI image, unlabelled at Mikey's call; the page never says it's his work. Swap in his own pair as soon as he has one. |
| Price in the hero ($129 both) | A price people can see early cuts "how much?" bounces. One price for any car, no "from". |
| AAA figures with the source linked | Clouded lights put out about 20% of new; restored, about 70% (AAA, December 2018). A safety reason to act in the dark months. |
| Restore vs replace vs kit | Replacement prices from Kelley Blue Book (2025), stated loosely ("several hundred+ per light"). Says plainly when replacing is the right call. |
| "Is yours worth restoring?" and fog-inside warning in the form | Saves him a drive for a job he can't fix, and honesty there makes the rest believable. |
| One-screen form: name, cell, car, town, under a green "I can get them clear" | Mikey: asking where the haze is was weird, "they would know"; it should tell them yes and get what he needs to text them. Sends to `/submit` with no total and `smsConsent:false`: he gets the alert and texts them himself. |
| Real Google reviews, word for word | Same rule as the rest of the site. No headlight-specific review exists yet. |

## Rules that still hold on this page

Real reviews word for word, prices from `PRICING.md`, no claim he can't back,
never licensed or insured, no em dashes, first person. `check-site.py` still
reads the page; only the shared header and the "Find me on" row are skipped
(`SKIP_DIRS` in `tools/site-header.py`, `STANDALONE` in `tools/check-site.py`).

## Waiting on Mikey

- "Usually stays clear one to three years" with the UV coat: a common figure,
  not his. Confirm or change it once he knows his coat.
- Taping off the paint around each light: the page says he does.
- His real before and after, and how long a pair takes him.
