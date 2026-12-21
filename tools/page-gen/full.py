import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *

# The Full Detail page IS /services/ (it has been since launch, and it's what
# every "Full Detail" link points at). Never make a second page for it.
# The lists are the interior and exterior pages' own checklists. No clay bar
# (Mikey, 2026-12-21). The old page also said "decontaminated" and "headlight
# wipe-down"; both are left off until Mikey says what they are.

CSS = """/* full detail page only */
.both{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:34px;text-align:left}
.both>div{border-radius:18px;background:linear-gradient(180deg,#1b1b1b,#131313);border:1.5px solid #262626;padding:22px 24px}
.both h3{font-size:1.25rem;font-weight:900;margin-bottom:8px}
.both h3 span{color:var(--red)}
.both li{list-style:none;display:flex;gap:12px;padding:10px 0;border-top:1px solid #242424;color:#d6d6d6;line-height:1.45}
.both li svg{flex:none;width:19px;height:19px;margin-top:2px;color:#4ade80}
.both+.cc-fine{margin-top:18px}
.ba .wide{grid-column:1/-1}
.ba .pair.land img{aspect-ratio:4/3}
.ba.io .pair div+div span{background:rgba(10,10,10,.8)}
.cc-card a.more{display:block}
@media (max-width:860px){.both{grid-template-columns:1fr}}
@media (max-width:560px){.tbl{font-size:.9rem}.tbl th,.tbl td{padding:12px 7px}.tbl thead th{letter-spacing:.04em}}
"""

def img(src, w, h, alt):
    return '<img src="%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">' % (src, w, h, alt)

def pair(a, b, la, lb, cap, cls=''):
    return ('      <figure%s>\n        <div class="pair land">\n          <div>%s<span>%s</span></div>\n          <div>%s<span>%s</span></div>\n        </div>\n'
            '        <figcaption>%s</figcaption>\n      </figure>\n' % (cls, a, la, b, lb, cap))

H = hero(
  h1='Full Car Detailing in Snohomish County',
  headline='The Whole Car. Inside and&nbsp;Out. One&nbsp;Visit. <span>Full Detail.</span>',
  lede="The complete interior and the complete exterior, done in your driveway. A Full Detail takes 3 to 5 hours and costs less than booking the two on their own. Twelve towns, Arlington down to Bothell.",
  cta='Get My Exact Price', cta_href='#booking',
  note='Pick your size, answer two questions, and the calculator shows your price in 60 seconds. You pay after the work, never a deposit.',
  pills=[('Sedan', '$369'), ('SUV or pickup', '$409'), ('Van or 3-row', '$449')], pills_label='Full Detail prices',
  img640='/images/job-lexus-suv-640.webp', img1200='/images/job-lexus-suv-1200.webp', w=1200, h=900,
  alt="White Lexus SUV on a driveway with the driver's door open and Mikey's cord on the ground",
  cap="Door open, both halves done. <b>This Lexus is one of my jobs.</b>")

M = answer("What's included in a full detail?",
  "A Full Detail from Mikey's Mobile Detailing in Snohomish, WA is the whole interior and the whole exterior in one visit, in your driveway. Inside, I vacuum everything, steam the seats and carpet, clean the leather, dash, vents, cup holders and mats, and do the glass. Outside, it's a hand wash and dry, wheels and tires, glass, door jambs and a spray sealant. It takes <strong>3 to 5 hours</strong> and costs <strong>$369</strong> for a sedan, <strong>$409</strong> for an SUV or pickup and <strong>$449</strong> for a van or 3-row.")

inside = ['Full vacuum: seats, carpets, under the seats and the trunk', 'Steam on the seats and carpet', 'Leather cleaned, seams included',
          'Dash, console and door panels wiped down', 'Vents, cup holders and door pockets', 'Floor mats pulled, cleaned, dried and put back', 'Inside glass and mirrors']
outside = ['Hand wash and dry, a fresh microfiber towel for each panel', 'Wheels and tires, brake dust out of the barrels', 'Outside glass, every window and both mirrors',
           'Door jambs', 'Spray sealant, about 2 to 3 months of water beading']
lst = lambda items: '<ul>' + ''.join('<li>%s<span>%s</span></li>' % (CHECK, x) for x in items) + '</ul>'
s = head2("What's in it", "Both Checklists, <em>One Price</em>", "It's my Interior Detail and my Exterior Detail, nothing left out of either one.")
s += '\n    <div class="both">\n      <div><h3>Inside</h3>%s</div>\n      <div><h3>Outside</h3>%s</div>\n    </div>\n' % (lst(inside), lst(outside))
s += '    <p class="cc-fine">More on each half: <a href="/services/interior.html" style="color:#ddd">the interior</a> and <a href="/services/exterior.html" style="color:#ddd">the exterior</a>.</p>\n'
s += ('    <div class="extras">\n      <h3>Extras, only if you want them</h3>\n      <ul>\n' + ''.join(
      '        <li><span>%s</span><b>%s</b></li>\n' % x for x in [
        ('Carpet shampoo', '$20'), ('Exterior polish, by hand', '$30'), ('Ceramic wax', '$20'), ('RainX on the outside glass', '$10'),
        ('RainX Anti-Fog on the inside glass', '$30'), ('<a href="/pet-hair-removal-car-detailing/">Heavy pet hair removal</a>', '$50 to $80')]) +
      '      </ul>\n    </div>')
M += sec(s)

M += sizepicker('full', (369, 409, 449), 'Your price', 'Pick Your Size. <em>See Your Price.</em>',
  "Tap your vehicle. The calculator opens with the Full Detail already picked, asks what shape the car is in, and shows your exact price.",
  "A car that <b>needs work</b> adds $30 and a <b>war zone</b> adds $60. No judgment at all, I've seen everything. After the price you can pick a time online or have me text you the quote.")

io = head2('The work', "Outside <em>and Inside</em>", "Real cars in real driveways, my own photos.")
io += '\n    <div class="ba io">\n'
io += pair(img('/images/job-escalade-640.webp', 640, 480, 'White Cadillac Escalade on a driveway after a detail'),
           img('/images/job-escalade-interior-640.webp', 640, 480, 'Cadillac Escalade steering wheel, curved dash screen and tan quilted leather'), 'Outside', 'Inside', '<b>Cadillac Escalade</b>')
io += pair(img('/images/mach-e-black-640.webp', 640, 436, 'Black Ford Mustang Mach-E with trees reflected in the hood'),
           img('/images/job-mach-e-interior-640.webp', 640, 480, 'Mustang Mach-E dash, center screen and black quilted seats'), 'Outside', 'Inside', '<b>Mustang Mach-E</b>')
io += pair(img('/images/job-corolla-640.webp', 640, 480, 'Dark gray Toyota Corolla on a gravel driveway with a red hose in front'),
           img('/images/job-corolla-interior-640.webp', 640, 480, 'Toyota Corolla dash and front seats with red and black seat covers'), 'Outside', 'Inside', '<b>Toyota Corolla</b>')
io += pair(img('/images/job-wrangler-red-640.webp', 640, 480, 'Red Jeep Wrangler on a driveway with both doors open'),
           img('/images/job-wrangler-interior-640.webp', 640, 480, 'Jeep Wrangler steering wheel, dash and rubber floor mat'), 'Outside', 'Inside', '<b>Jeep Wrangler</b>')
io += '    </div>'
M += sec(io)

m = head2('The math', 'One Visit or <em>Two</em>', "If only one side needs it, book one side. If both do, this is what doing them together saves.")
m += '''
    <div class="tblwrap"><table class="tbl">
      <thead><tr><th>Size</th><th>Two visits</th><th>Full Detail</th><th>You save</th></tr></thead>
      <tbody>
        <tr><td><b>Sedan</b></td><td>$249 + $199</td><td class="n">$369</td><td>$79</td></tr>
        <tr><td><b>SUV or pickup</b></td><td>$289 + $239</td><td class="n">$409</td><td>$119</td></tr>
        <tr><td><b>Van or 3-row</b></td><td>$329 + $279</td><td class="n">$449</td><td>$159</td></tr>
      </tbody>
    </table></div>
    <p class="cc-fine">Prices before condition and extras. <a href="/car-detailing-cost-snohomish-county/" style="color:#ddd">Everything I charge, in one place</a></p>'''
M += sec(m, alt=True)

ba = head2('Before and after', 'What It <em>Looked Like First</em>', "My own jobs, shot before I started and after I finished.")
ba += '\n    <div class="ba">\n'
ba += pair(img('/images/job-wrangler-cargo-before-640.webp', 640, 480, 'Jeep cargo area before cleaning, with leaves, twigs and dirt across the mat'),
           img('/images/job-wrangler-cargo-after-640.webp', 640, 480, 'The same Jeep cargo area after cleaning, bare mat and clean carpet edge'), 'Before', 'After',
           '<b>Jeep cargo area.</b> Leaves and twigs out of the mat, the carpet edge and the latch.', ' class="wide"')
for f, alt, cap in [
    ('floor-mat', 'Rubber floor mat side by side: toys, wrappers and crumbs on the left, clean on the right', '<b>Back seat floor.</b> Toys, wrappers and crumbs on the left, the same mat on the right.'),
    ('console', 'Console side by side: dirty cup holders, cords and dusty pink mats on the left, clean on the right', '<b>Console and mats.</b> Left is how I found it, right is how I left it.')]:
    ba += ('      <figure class="one">\n        <img src="/images/job-%s-before-after-640.webp" srcset="/images/job-%s-before-after-640.webp 640w, /images/job-%s-before-after-1200.webp 1200w" '
           'sizes="(max-width:860px) 100vw, 540px" width="1200" height="758" alt="%s" loading="lazy" decoding="async">\n        <figcaption>%s</figcaption>\n      </figure>\n' % (f, f, f, alt, cap))
ba += '    </div>'
M += sec(ba)

c = head2('Is it the right one?', "When a Full Detail <em>Makes Sense</em>", "And when I'd point you at something else.")
c += '\n' + cards([
 ('check', 'Both sides need it', 'Crumbs or stains inside, grime outside, and it\'s been 6 months or more. That\'s this one.'),
 ('kid', 'Only the inside is bad', 'Save the money. <a class="more" href="/services/interior.html">Interior Detail, from $249 &rarr;</a>'),
 ('drop', 'Only the outside is bad', 'Same answer. <a class="more" href="/services/exterior.html">Exterior Detail, from $199 &rarr;</a>'),
 ('search', 'Swirls and scratches', 'A detail cleans paint, it doesn\'t level it. <a class="more" href="/paint-correction-snohomish-county/">Paint correction, from $400 &rarr;</a>'),
])
M += sec(c, alt=True)

t = head2('How long', '3 to 5 Hours, <em>in Your Driveway</em>', "I give you a clear time window when we confirm. You don't have to be home for any of it.")
t += '''
    <div class="times">
      <div><span>A Full Detail</span><b>3&ndash;5 hrs</b><p>Depends on the size of the car and how it's been living.</p></div>
      <div><span>After that</span><b>Clean Club</b><p>I come back every 4 or 8 weeks at $125 a visit, so it never gets that far again.</p></div>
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
 ('Mary M.', "Mikey was great to work with. My car looks better than ever. I got an interior and exterior detail. And it was the best! My favorite mobile detailer in snohomish for sure. (I've tried a lot) I definitely will be hiring Mikey again."),
 ('Rosie R.', 'Mikey gave my car a flawless shine for an amazingly good price. He was super professional, on time, and made the whole process easy. I love how my car looks and feels fresh inside and out. Definitely my go-to for monthly detailing!'),
]))

M += area('Where I work', 'Twelve Towns, <em>Same Price</em>', 'I do Full Details at homes and workplaces in all twelve towns I serve.', [
  'Same price in every one of them, no travel fee.',
  "Somewhere close by that isn't on the list? Text me and ask."])

R = ' style="color:var(--red);"'
M += faq([
 ('How much does a full detail cost?', 'A Full Detail is $369 for a sedan, $409 for an SUV or pickup and $449 for a van or 3-row. A car that needs work adds $30 and a war zone adds $60. Heavy pet hair removal is $50 to $80 on top. Pick your size on this page and the calculator gives you the exact number.'),
 ('How long does a full detail take?', 'A Full Detail takes 3 to 5 hours, depending on the size of the car and its condition. <a href="/how-long-does-car-detailing-take/"' + R + '>See the full time breakdown</a>.'),
 ("What's the difference between a full detail and a car wash?", 'A car wash rinses the outside in a few minutes. A Full Detail is the seats, carpets, dash, vents, glass, wheels, door jambs and paint, by hand. <a href="/mobile-detailing-vs-car-wash/"' + R + '>When a wash is enough, and when it isn\'t</a>.'),
 ('Can I do the interior and exterior on different days?', 'You can, but it costs more: $79 more on a sedan, $119 on an SUV or pickup and $159 on a van or 3-row.'),
 ('How often should I get a full detail?', 'For most cars, <a href="/blog/how-often-should-you-detail-your-car/"' + R + '>every 4 to 6 months</a>. The Clean Club keeps it up in between: every 4 or 8 weeks, $125 a visit.'),
 ('Do you do paint correction or ceramic coating too?', 'Yes, as their own services. <a href="/paint-correction-snohomish-county/"' + R + '>Paint correction</a> starts at $400 and <a href="/ceramic-coating-snohomish-county/"' + R + '>ceramic coating</a> at $500. I quote both once I\'ve seen the paint.'),
 ('Do you need access to water and power?', "Yes. I need an outdoor water spigot and a power outlet I can reach. Using yours is how I keep my prices where they are. If you really don't have one, tell me when you book: I can bring water and power if I have to."),
 ('What should I do before you get here?', 'Pull out personal items, papers, child seats if you can, and anything in the trunk or glove box. The more I can reach, the better it comes out.'),
 ('When and how do I pay?', "You pay when I'm done and you're happy with it, not before. I take cash, check, Venmo or Zelle. No cards right now."),
 ("What if I'm not happy with the result?", "We do a walkthrough together when I'm done. Anything off gets fixed on the spot. Notice something later? I come back free. Still not 100%? Full refund."),
], related=[
 ('/services/interior.html', 'Interior Detail'), ('/services/exterior.html', 'Exterior Detail'), ('/snohomish/truck-detailing.html', 'Truck detailing'),
 ('/paint-correction-snohomish-county/', 'Paint correction'), ('/ceramic-coating-snohomish-county/', 'Ceramic coating'), ('/pet-hair-removal-car-detailing/', 'Pet hair removal'),
 ('/mill-creek/ceramic-coating.html', 'Ceramic coating in Mill Creek'), ('/monroe/ceramic-coating.html', 'Ceramic coating in Monroe'), ('/blog/how-to-pick-a-mobile-detailer/', 'How to pick a detailer'),
])

A = final('Full Detail', 'Ready When <em class="nw">You Are</em>', 'Pick your size and see your exact price in 60 seconds. Then pick a time online, or have me text you the quote.',
          'Get My Exact Price', '#booking', ['Pay after the work', 'No deposit', 'Your driveway', 'Same detailer every time'])

page(path='services/index.html',
     title="Full Car Detailing Snohomish County | Mikey's Mobile Detailing",
     desc="Full mobile car detailing in Snohomish County, WA. Interior and exterior in your driveway, from $369. 44+ five-star Google reviews.",
     ogdesc="The complete interior and exterior in one visit, in your driveway. Sedan $369, SUV or pickup $409, van or 3-row $449.",
     crumbs=[('Full Car Detailing Snohomish County', SITE + '/services/')],
     comment='Full Detail page, rebuilt 2026-12-21 the same way as the interior and exterior pages. Written by tools/page-gen/full.py',
     hero=H, main=M, after_main=A, extra_css=CSS,
     footer_line='Full, interior and exterior detailing in twelve towns, Arlington down to Bothell. Based in Snohomish, WA.')
finish()
