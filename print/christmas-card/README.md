# Christmas card (to customers)

Asked for by Mikey on 2026-12-07: a card from him to about 50 customers.
Not served (`_config.yml` excludes `print/`).

![front and back](mockup.png)

A flat 5 x 7 in card for an A7 envelope (5.25 x 7.25). Front: the logo truck
with a tree tied on the roof, string lights, snow, MERRY CHRISTMAS. Back: a
short thank-you in his voice, four blank lines for a note in his own
handwriting, "Mikey", the horizontal logo, phone and site.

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
