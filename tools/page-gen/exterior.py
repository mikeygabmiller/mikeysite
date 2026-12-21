import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *

# What's in the detail is only what the old exterior page already promised
# (hand wash and dry, wheels and tires, outside glass, spray sealant, door
# jambs). No clay bar: Mikey, 2026-12-21. Ask him before adding iron remover.
# Tire shine is by request (Mikey, 2026-12-21), so it isn't in the checklist.

CSS = """/* exterior page only: the wash photo beside its text, and an odd last card */
.incl li:last-child:nth-child(odd){grid-column:1/-1}
.cc-card a.more{display:block}
.wash{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:center;text-align:left}
.wash figure{margin:0;border-radius:18px;overflow:hidden;border:1px solid #262626;background:#151515}
.wash img{display:block;width:100%;height:auto}
.wash figcaption{padding:12px 16px;font-size:.92rem;color:#d6d6d6}
.wash .prose{margin:0}
.wash .prose p{color:#d2d2d2}
@media (max-width:860px){.wash{grid-template-columns:1fr;gap:26px}}
"""

H = hero(
  h1='Mobile Exterior Car Detailing in Snohomish County',
  headline='Road Film, Brake Dust, Sap. Off&nbsp;Your&nbsp;Car. <span>Exterior Detail.</span>',
  lede="I wash and dry it by hand, clean the wheels, tires and outside glass, wipe the door jambs and put a spray sealant on the paint, in your driveway. It takes about 1 to 2 hours. Twelve towns, Arlington down to Bothell.",
  cta='Get My Exact Price', cta_href='#booking',
  note='Pick your size, answer two questions, and the calculator shows your price in 60 seconds. You pay after the work, never a deposit.',
  pills=[('Sedan', '$199'), ('SUV or pickup', '$239'), ('Van or 3-row', '$279')], pills_label='Exterior Detail prices',
  img640='/images/job-rav4-red-640.webp', img1200='/images/job-rav4-red-1200.webp', w=1200, h=900,
  alt="Red Toyota RAV4 with clean paint and wheels on a driveway, with Mikey's cords still on the ground",
  cap="Cords still on the driveway. <b>This RAV4 is one of my jobs.</b>")

M = answer('Who does exterior car detailing in Snohomish County?',
  "I do. I'm Mikey, of Mikey's Mobile Detailing in Snohomish, WA, and I detail the outside of cars in your driveway in twelve towns from Arlington to Woodinville. An Exterior Detail is <strong>$199</strong> for a sedan, <strong>$239</strong> for an SUV or pickup and <strong>$279</strong> for a van or 3-row: hand wash and dry, wheels and tires, exterior glass, a spray sealant and the door jambs. It takes about 1 to 2 hours.")

incl = [
 ('Hand wash and dry', 'A fresh microfiber towel for each panel.'),
 ('Wheels and tires', 'Brake dust pulled out of the barrels and from around the lugs.'),
 ('Outside glass', 'Every window and both mirrors, no streaks.'),
 ('Door jambs', 'The dirty edge you see every time the door opens.'),
 ('Spray sealant on the paint', 'About 2 to 3 months of water beading and easier washing.'),
]
s = head2("What's in it", "Same Checklist, <em>Every Car</em>", "Everything below is in the price. Nothing gets added halfway through the job.")
s += '\n    <ul class="incl">\n' + ''.join('      <li>%s<span><b>%s</b><span>%s</span></span></li>\n' % (CHECK, a, b) for a, b in incl) + '    </ul>\n'
s += ('    <div class="extras">\n      <h3>Extras, only if you want them</h3>\n      <ul>\n'
      '        <li><span>Exterior polish<small>Done by hand, for paint that has gone dull because it\'s been a while.</small></span><b>$30</b></li>\n'
      '        <li><span>Ceramic wax<small>Rain beads up, and road grime has a harder time sticking.</small></span><b>$20</b></li>\n'
      '        <li><span>RainX on the outside glass<small>Water runs off the windshield while you drive.</small></span><b>$10</b></li>\n'
      '      </ul>\n    </div>')
M += sec(s)

M += sizepicker('exterior', (199, 239, 279), 'Your price', 'Pick Your Size. <em>See Your Price.</em>',
  "Tap your vehicle. The calculator opens with the Exterior Detail already picked, asks what shape the car is in, and shows your exact price.",
  "A car that <b>needs work</b> adds $30 and a <b>war zone</b> adds $60. No judgment at all, I've seen everything. After the price you can pick a time online or have me text you the quote. "
  "Inside needs it too? A <a href=\"/services/\">Full Detail</a> is $369 to $449. On a sedan that's $79 less than booking the two separately.")

M += sec('''    <div class="wash">
      <figure>
        <img src="/images/job-foam-sedan-640.webp" srcset="/images/job-foam-sedan-640.webp 640w, /images/job-foam-sedan-1200.webp 1200w" sizes="(max-width:860px) 100vw, 560px" width="1200" height="900" alt="Chevy Malibu covered in thick white foam from roof to tires, partway through a wash" loading="lazy" decoding="async">
        <figcaption>Chevy Malibu, partway through the wash.</figcaption>
      </figure>
      <div class="prose">
        <span class="cc-eyebrow">How I wash it</span>
        <h2 class="cc-h2">One Clean Towel <em>Per Panel</em></h2>
        <p>Most of the dirt on a car is down low, and it's gritty. Wipe the rocker panel, then wipe the hood with the same towel, and you've dragged that grit across the hood.</p>
        <p>So every panel gets its own fresh microfiber. The grit off the bottom of your car never goes back on the top.</p>
        <p>Brushes at an automatic wash are one of the ways paint gets that spiderweb of swirls you see in the sun. <a href="/mobile-detailing-vs-car-wash/">Detail or car wash: which one you need</a>.</p>
      </div>
    </div>''', center=False)

c = head2('Before you book', "What Comes Off, <em>What Doesn't</em>", "Some marks sit on the paint and some are in it. An Exterior Detail takes care of the first kind. I'd rather you know that now.")
c += '\n' + cards([
 ('tree', 'Tree sap', 'Comes off. If the car is covered in it, that takes longer, and I tell you when I quote it. <a class="more" href="/blog/how-to-get-tree-sap-off-a-car/">Getting sap off &rarr;</a>'),
 ('drop', 'Water spots', 'Spots sitting on top come off. Rings that have etched into the clear coat need polishing. <a class="more" href="/blog/water-spots-on-car-paint/">Which kind are yours? &rarr;</a>'),
 ('search', 'Swirls and scratches', "A wash can't take these out. They're in the clear coat, and that's paint correction, from $400. <a class=\"more\" href=\"/paint-correction-snohomish-county/\">Paint correction &rarr;</a>"),
 ('sun', 'Foggy headlights', 'Not part of an Exterior Detail. Text me a photo and I\'ll give you a price. <a class="more" href="/blog/headlight-restoration-worth-it/">When it\'s worth it &rarr;</a>'),
])
M += sec(c, alt=True)

t = head2('How long', 'About <em>1 to 2 Hours</em>', "I give you a clear time window when we confirm. You don't have to be home for any of it.")
t += '''
    <div class="times">
      <div><span>Most cars</span><b>1&ndash;2 hrs</b><p>Sedans toward 1, trucks and vans toward 2.</p></div>
      <div><span>Heavy mud, sap or oxidation</span><b>Longer</b><p>I tell you when I quote it, not after.</p></div>
    </div>
    <p class="cc-fine"><a href="/how-long-does-car-detailing-take/" style="color:#ddd">How long every kind of detail takes</a></p>'''
M += sec(t)

d = head2('The day of', 'How It <em>Goes</em>', "No shop, no drop-off, no waiting room.")
d += '\n' + steps([
 ('tag', '60 seconds', 'Get your price', 'Pick your size above and answer two questions. You see one price for your car, not a range.'),
 ('cal', 'Online', 'Pick a time', 'The calculator shows my real openings: weekday afternoons and Saturdays. Or have me text you the quote.'),
 ('plug', 'At your place', 'I pull up', 'I bring the tools and products. All I need from you is an outdoor spigot and a power outlet I can reach.'),
 ('wallet', 'After the work', 'Walk around, then pay', 'We look it over together and I fix anything you point at. Then cash, check, Venmo or Zelle.'),
])
M += sec(d, alt=True)

M += sec(reviews([
 ('Debra H.', 'Mike did an excellent job on our older car! We have to keep it outdoors, so it had gathered quite a bit of dirt. After his careful work it looks almost like new again! Recommended service by a very nice young man!'),
 ('Jason B.', 'Mikey has attention to detail with schedule, workmanship and price! A joy to work with and my Silverado and 28 foot travel trailer look great!'),
]))

g = head2('The work', "Cars I've <em>Detailed</em>", "Real cars in real driveways, my own photos.")
g += '\n' + gallery([
 ('/images/job-superduty-640.webp', '/images/job-superduty-1200.webp', 1200, 900, 'Black Ford Super Duty with trees reflected in the hood, doors open on a gravel drive', 'Ford Super Duty'),
 ('/images/job-roadster-640.webp', None, 640, 480, 'Red classic Ford roadster with polished chrome bumpers and wire wheels', 'Classic Ford roadster'),
 ('/images/job-silverado-640.webp', None, 640, 480, 'Gray Chevy Silverado with a clean chrome bumper on a gravel drive under the firs', 'Chevy Silverado'),
 ('/images/job-wrangler-red-640.webp', None, 640, 480, 'Red Jeep Wrangler on a driveway with both doors open', 'Jeep Wrangler'),
 ('/images/job-impreza-640.webp', None, 640, 480, 'White Subaru Impreza with clean wheels on a gravel driveway', 'Subaru Impreza'),
])
M += sec(g, alt=True)

M += area('Where I work', 'Twelve Towns, <em>Same Price</em>', 'I do Exterior Details at homes and workplaces in all twelve towns I serve.', [
  'Same price in every one of them, no travel fee.',
  "Somewhere close by that isn't on the list? Text me and ask."])

R = ' style="color:var(--red);"'
M += faq([
 ('How much does exterior car detailing cost in Snohomish?', 'An Exterior Detail is $199 for a sedan, $239 for an SUV or pickup and $279 for a van or 3-row. A car that needs work adds $30 and a war zone adds $60. Pick your size on this page and the calculator gives you the exact number, or see the <a href="/car-detailing-cost-snohomish-county/"' + R + '>full pricing breakdown</a>.'),
 ('How long does an exterior detail take?', 'About 1 to 2 hours. Heavy mud, sap or oxidation can push it longer, and I tell you when I quote it. <a href="/how-long-does-car-detailing-take/"' + R + '>See the full time breakdown</a>.'),
 ('How long does the sealant last?', 'About 2 to 3 months. While it\'s on there, water beads and the car is easier to wash. If you want years of protection instead, that\'s a <a href="/ceramic-coating-snohomish-county/"' + R + '>ceramic coating</a>, from $500.'),
 ('Will an exterior detail take out scratches?', 'No. Scratches and swirls are in the clear coat, and washing can\'t reach them. Light ones polish out with <a href="/paint-correction-snohomish-county/"' + R + '>paint correction</a>, from $400. If your fingernail catches on it, polishing can make it less noticeable but it needs touch-up paint. <a href="/blog/can-scratches-be-buffed-out/"' + R + '>How to tell which one you have</a>.'),
 ('Do you need access to water and power?', "Yes. I need an outdoor water spigot and a power outlet I can reach, and a spot to park. Using yours is how I keep my prices where they are. If you really don't have one, tell me when you book: I can bring water and power if I have to."),
 ('What if it rains on my appointment day?', "Light rain isn't an issue. I have a canopy, or we reschedule at no charge. If a downpour is coming I'll reach out the day before and we'll find a better time."),
 ('Do I need to be home during the service?', "No. As long as I have access to the car and a place to park, you can be at work or running errands. I'll text when I'm done."),
 ('Do you detail trucks?', 'Yes. A pickup is $239 for the outside. The <a href="/snohomish/truck-detailing.html"' + R + '>truck page</a> has the rest.'),
 ('When and how do I pay?', "You pay when I'm done and you're happy with it, not before. I take cash, check, Venmo or Zelle. No cards right now."),
 ("What if I'm not happy with the result?", "We walk around it together when I'm done, and I fix anything you point at. If something comes up in the next 3 weeks, I come back and touch it up free. Still not right? Full refund."),
], related=[
 ('/services/', 'Full Detail, inside and out'), ('/services/interior.html', 'Interior Detail'), ('/ceramic-coating-snohomish-county/', 'Ceramic coating'),
 ('/paint-correction-snohomish-county/', 'Paint correction'), ('/car-detailing-cost-snohomish-county/', 'What detailing costs here'), ('/reviews/', 'All my reviews'),
])

A = final('Exterior Detail', 'Ready When <em class="nw">You Are</em>', 'Pick your size and see your exact price in 60 seconds. Then pick a time online, or have me text you the quote.',
          'Get My Exact Price', '#booking', ['Pay after the work', 'No deposit', 'Your driveway', 'Same detailer every time'])

page(path='services/exterior.html',
     title="Exterior Car Detailing in Snohomish, WA | Mikey's Mobile Detailing",
     desc="Mobile exterior car detailing in Snohomish, WA. Hand wash, wheel deep clean, spray sealant. From $199. I come to your driveway. Get an instant quote.",
     ogdesc="Outside-only detail in your driveway. Sedan $199, SUV or pickup $239, van or 3-row $279. Twelve towns around Snohomish.",
     crumbs=[('Services', SITE + '/services/'), ('Exterior Car Detailing in Snohomish, WA', SITE + '/services/exterior.html')],
     comment='Exterior Detail page, rebuilt 2026-12-21 the same way as the interior page: his own job photos, price by size up top, and the size picker into the quote calculator. Written by tools/page-gen/exterior.py',
     hero=H, main=M, after_main=A, extra_css=CSS,
     footer_line='Exterior, interior and full detailing in twelve towns, Arlington down to Bothell. Based in Snohomish, WA.')
finish()
