# Christmas card (to customers)

Asked for by Mikey on 2026-12-07: a card from him to about 50 customers.
Not served (`_config.yml` excludes `print/`).

![front and back](mockup.png)

A flat 5 x 7 in card for an A7 envelope (5.25 x 7.25).

**Front (Mikey's pick, 2026-12-07):** his nativity painting in a gold
church-window arch on a navy starry night with a thin gold border, then
MERRY CHRISTMAS (Cormorant Garamond italic, gold), "from" and his normal
side-by-side logo (`social/brand/logo-final/transparent-png/horizontal-dark.png`).
That's the default build. Everything he was shown on the way there still
builds from the same script: `FRONT_STYLE` (picture, bleed, combo, type,
logo, line, line-cream, silhouette), `ARCH`, `PIC_BG` (stars, blur, navy,
green, damask), `LOGO_THEME`, `SIG=tree` for the truck-and-tree lockup, and
`NATIVITY` / `ART_ASPECT` for another picture. The comparison sheets he
picked from are the `front-*.png` and `*-choices.png` files here.

The `picture` front is a nativity
scene Mikey supplied and has permission to use (`assets/nativity.jpg`,
2026-12-07) in a thin gold frame over a blurred, darkened copy of the same scene,
then MERRY CHRISTMAS (Cormorant Garamond italic, gold) and the logo truck
and tree beside FROM MIKEY'S MOBILE DETAILING, so it's plainly from him. The file he sent was only 456 x 800 px, so on 2026-12-07 it was upscaled 4x
with Real-ESRGAN (x4 weights, CPU) to 1824 x 3200, about 600 dpi in its
frame. Sharper than a plain stretch, but it can't invent detail that wasn't
there: swap in the original full-size file (same name) if he finds it.
Back: a small cross and Luke 2:14 (Douay-Rheims: "Glory to God in the
highest, and on earth peace to men of good will"), set small and grey so it
doesn't stand out (Mikey, 2026-12-07: traditional Catholic, in English),
then Merry Christmas, a thank-you
for supporting the business, blank lines for a note, "God bless," and a line
where Mikey signs each card himself (his call, 2026-12-07: nothing printed
there), then the horizontal logo, phone and site.

## The truck and tree (`assets/truck-tree.png`)

Mikey's ask (2026-12-07): his exact logo, with AI used for the tree and
nothing else. So the truck, grille and foam are
`social/brand/logo-final/transparent-png/icon.png` untouched, and only the
tree and its star came from a Canva AI image, cut out and placed behind the
roof (the logo covers the trunk). The tree was upscaled about 4.6x, so it
prints around 150 dpi: fine for a tree at card size, too soft to blow up
for a sign or a shirt.

```
cd print/tools && npm install && npm run xmas
```

(In a cloud session, add `CHROME_PATH=/opt/pw-browsers/chromium`.)

## What it leaves out, on purpose

A thank-you card, not an ad: no price, no offer, no review count, no QR to
the calculator. Same facts-table rules as every print piece (first person,
no em dash, never "licensed" or "insured"); the generator fails on any of
them.

## Files

| File | For |
|---|---|
| `print-files/5x7/front.pdf`, `back.pdf` | a printer's 5x7 flat card (0.125 in bleed) |
| `print-files/letter/fold.pdf` | home printer or UPS Store: one side on 11 x 8.5 cardstock, cut, fold, gives a folded 5 x 7 card |

## Mailing

One Forever stamp (82 cents since July 12, 2026) covers a 5 x 7 card in a
rectangular A7 envelope under 1 oz. A square envelope costs extra (the
non-machinable surcharge). USPS's send-by date for First-Class Mail to
arrive before December 25, 2026 is **Thursday, December 17**.
Customer addresses come from the dashboard's bookings; never put one in
this repo (it's public).
