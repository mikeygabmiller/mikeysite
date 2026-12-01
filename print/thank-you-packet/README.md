# Thank-you packet: Louis's after-the-job envelope

Louis's idea (voicemail, 2026-12-01): when he finishes a job, the customer
gets an envelope like the one a realtor hands over at closing. Inside are his
other services, his lighting, a review ask and one card for Mikey's Mobile
Detailing with a discount. Louis hands out 2 to 4 a day (his estimate). Mikey
designs it, and his card goes in free.

![all five](mockup-all-five-SAMPLE.jpg)

Five 5 x 7 in cards, one side each, for an A7 envelope (5.25 x 7.25). Each
card looks like the site its QR code opens:

| Card | Look | QR opens |
|---|---|---|
| 1 Thank you + review ask | trinityexteriorco.com (white, blue, marker) | his Google reviews |
| 2 What else I clean | trinityexteriorco.com | homepage, `utm_source=thankyoupacket` |
| 3 Christmas lights | /lights (night blue, yellow) | /lights |
| 4 Permanent lighting | /permanent-lighting (navy, gold) | /permanent-lighting |
| 5 Mikey's Mobile Detailing | mikeysdetailing.com (black, red, gold) | `/?utm_source=trinitypacket&utm_medium=print#booking` |

```
cd print/tools && npm run packet                   # SAMPLE files, "$__ off"
MK_OFFER='$40 off' npm run packet                  # once Mikey sets the amount
```

The generator stops on an em dash, timers, "licensed/insured" on Mikey's
card, Trinity's banned phrases, copy outside the safe area, or a QR code that
doesn't decode.

## Before anything prints

**Mikey**
1. **The discount amount.** It's a new offer, so it's his call. Anything
   with `-SAMPLE` in the name never goes to a printer. Also decide whether it
   expires. If it doesn't, the card can sit in a drawer for years and still
   be honored.
2. A Full Detail is $369 and most first visits are smaller, so a flat dollar
   amount costs him the same on every job. Pick it against an Exterior
   ($199), the cheapest.

**Louis** (only facts from Trinity's `CLAUDE.md` and his live pages, checked 2026-12-01)
1. **Which phone number.** Every page on his site says 425-325-4152; Trinity's
   `CLAUDE.md` still says 425-595-7758. The cards use 325-4152.
2. **The review QR** goes to his `share.google` reviews link. A direct
   "write a review" link from his Business Profile (Ask for reviews) skips a tap.
3. **The roof photo on card 2** (from his homepage, 640 px) is labelled "A roof
   I cleaned". Confirm it's his job and send the original from his phone.
4. **Review count**: 34 as of 2026-09-24. Recheck.
5. **Permanent lighting card** copy is taken from his /permanent-lighting
   page, with its Govee disclaimer. "We go over the finished install and how
   it works, together" rewords his "Review the completed installation and
   basic operation with you".
6. Who pays for printing, and who keeps the cards updated when a price or
   review count changes.

## Printing (estimate, not yet quoted)

Five 5 x 7 flat cards, 14 or 16 pt, one side, 250 to 500 of each, from any
postcard printer (55Printing, VistaPrint), plus A7 envelopes. Upload each
`print-files/*.pdf` (5.25 x 7.25 with 1/8 in bleed). Get the real price at
checkout before anyone pays; `../ORDERING.md` rules apply.

## Tracking

Mikey's QR tags visits `trinitypacket`. Also ask "How'd you hear about me?"
and listen for "Louis" or "the card". That's how you'll know if it pays off.
