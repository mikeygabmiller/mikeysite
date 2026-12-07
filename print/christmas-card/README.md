# Christmas card (to customers)

Asked for by Mikey on 2026-12-07: a card from him to about 50 customers.
Not served (`_config.yml` excludes `print/`).

![front and back](mockup.png)

A flat 5 x 7 in card for an A7 envelope (5.25 x 7.25). Front, three
versions, picked with `FRONT_STYLE` (`front-choices.png` shows them side by
side):

- `line` (the default): a simple line drawing of the Nativity (star, stable,
  Mary, Joseph and the Child in the manger), gold on navy in a thin gold
  border. Drawn by hand as SVG (`assets/nativity-line.svg`), so it's sharp at
  any size and owes nobody a license. Mikey's idea, 2026-12-07: "a simple
  outline type thing".
- `line-cream`: the same drawing in the logo red on cream.
- `picture`: the framed painting below.

All three end with MERRY CHRISTMAS (Cormorant Garamond italic) and the logo
truck and tree beside FROM MIKEY'S MOBILE DETAILING.

The `picture` front is a nativity
scene Mikey supplied and has permission to use (`assets/nativity.jpg`,
2026-12-07) in a thin gold frame over a blurred, darkened copy of the same scene,
then MERRY CHRISTMAS (Cormorant Garamond italic, gold) and the logo truck
and tree beside FROM MIKEY'S MOBILE DETAILING, so it's plainly from him. The file he sent was only 456 x 800 px, so it's upscaled and
prints around 160 dpi: soft up close. Swap in the original full-size file
(same name) and rerun if he finds it.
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
