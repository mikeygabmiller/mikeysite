import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *

# The Full Detail page IS /services/ (it has been since launch, and it's what
# every "Full Detail" link points at). Never make a second page for it.
# The words are the ones PR 369 wrote for this page from how Mikey texts
# (2026-12-21), kept as they were and moved into this layout. No clay bar.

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
  h1='Full Car Detailing, Snohomish County',
  headline='Full Car Detailing <span>in Your Driveway</span>',
  lede="The whole car, inside and out, in one visit. It takes me 3 to 5 hours and you don't have to go anywhere. <strong>You don't pay until you love it.</strong>",
  cta='Get My Exact Price', cta_href='#booking',
  note='Pick your size, answer two questions, and the calculator shows your price in 60 seconds.',
  pills=[('Sedan', '$369'), ('SUV or pickup', '$409'), ('Van or 3-row', '$449')], pills_label='Full Detail prices',
  img640='/images/job-lexus-suv-640.webp', img1200='/images/job-lexus-suv-1200.webp', w=1200, h=900,
  alt="White Lexus SUV on a driveway with the driver's door open and Mikey's cord on the ground",
  cap="<b>This Lexus is one of my jobs.</b>")

M = answer("What's included in a full detail?",
  "A full detail at Mikey's Mobile Detailing in Snohomish, WA is the <strong>whole interior and the whole exterior in one visit</strong>, in your driveway. Inside: a deep vacuum of the seats, carpets and trunk, steam cleaning on the seats and carpets, leather cleaned, the dash, console, door panels, vents and cup holders wiped down, and the floor mats pulled and cleaned. Outside: a hand wash with a fresh microfiber towel for each panel, wheels and tires, a spray sealant, the glass and the door jambs. It takes <strong>3 to 5 hours</strong> and costs <strong>$369 for a sedan, $409 for an SUV or pickup, $449 for a van or 3-row</strong>, plus $30 or $60 if it's really rough. You pay after we walk around it together.")

w = head2('What it is', "How It's Different <em>From a Wash</em>")
w += '''
    <div class="prose">
      <p>A wash does the outside. A full detail is the outside plus the seats, the carpets, the dash and the vents. I do it in your driveway and it takes me 3 to 5 hours.</p>
      <p>People usually call me when something finally pushed them over the edge: a coffee that went everywhere, two years of dog hair, or they're about to sell it. Or it's never been done. All of that is fine. No judgment, I've seen it all.</p>
      <p>I won't tell you every stain comes out, because some don't. I'll get it as clean as it will go, and you will definitely see a difference.</p>
      <p>Still comparing detailers? <a href="/blog/how-to-pick-a-mobile-detailer/">Here's what I'd ask</a>, and ask me too.</p>
      <p><a href="/blog/detailing-a-car-before-selling-it/">Selling the car? Read this first.</a></p>
    </div>'''
M += sec(w)

inside = ['Vacuum the seats, carpets and trunk, and down in the cracks', 'Steam clean the seats and carpets', 'Clean the leather, if you have it',
          'Wipe down the dash, console and door panels', 'Clean out the vents, cup holders and door pockets', 'Pull the floor mats, clean them and put them back',
          'Inside of the windows and the mirrors', 'Door jambs']
outside = ['Hand wash, with a fresh microfiber towel for each panel', 'Wheels and tires, brake dust included', 'Outside of the windows and the mirrors',
           'Spray sealant, so water beads up for 2 to 3 months', 'Wipe down the headlights (restoring cloudy ones is separate)', 'Then we walk around it together']
lst = lambda items: '<ul>' + ''.join('<li>%s<span>%s</span></li>' % (CHECK, x) for x in items) + '</ul>'
s = head2("What's included", "What I Do <em>to the Car</em>", "All of this is in the price.")
s += '\n    <div class="both">\n      <div><h3>Interior</h3>%s</div>\n      <div><h3>Exterior</h3>%s</div>\n    </div>\n' % (lst(inside), lst(outside))
s += '    <p class="cc-fine">More on each half: <a href="/services/interior.html" style="color:#ddd">the interior</a> and <a href="/services/exterior.html" style="color:#ddd">the exterior</a>.</p>\n'
s += ('    <div class="extras">\n      <h3>Extras, only if you want them</h3>\n      <ul>\n' + ''.join(
      '        <li><span>%s</span><b>%s</b></li>\n' % x for x in [
        ('Carpet shampoo', '$20'), ('Exterior polish, by hand', '$30'), ('Ceramic wax', '$20'), ('RainX on the outside glass', '$10'),
        ('RainX Anti-Fog on the inside glass', '$30'), ('<a href="/pet-hair-removal-car-detailing/">Heavy pet hair removal</a>', '$50 to $80')]) +
      '      </ul>\n    </div>')
M += sec(s)

M += sizepicker('full', (369, 409, 449), 'Your price', 'Pick Your Size. <em>See Your Price.</em>',
  "Tap your vehicle. The calculator opens with the Full Detail already picked, asks what shape the car is in, and shows your exact price.",
  "A car that <b>needs work</b> adds $30 and a <b>war zone</b> adds $60. After the price you can pick a time online or have me text you the quote.")

io = head2('The work', "Cars <em>I've Done</em>", 'My own photos.')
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

m = head2('One visit or two', 'If You <em>Split It Up</em>', "You can do the inside and the outside on different days, but it costs more.")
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

ba = head2('The work', 'Before <em>and After</em>', 'My own photos, before I started and after I finished.')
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

c = head2('Other services', "Not After a <em>Full Detail?</em>", "If only one side of the car needs it, just do that side.")
c += '\n' + cards([
 ('kid', 'Only the inside', 'Crumbs, stains or dog hair, and the outside is fine. <a class="more" href="/services/interior.html">Interior Detail, $249 to $329 &rarr;</a>'),
 ('drop', 'Only the outside', 'The inside is fine and the paint is dirty. <a class="more" href="/services/exterior.html">Exterior Detail, $199 to $279 &rarr;</a>'),
 ('search', 'Swirls in the paint', 'That\'s a separate job. Text me a photo and I\'ll quote it. <a class="more" href="/paint-correction-snohomish-county/">Paint correction, from $400 &rarr;</a>'),
 ('shield', 'Protection that lasts years', 'Also separate, and quoted from a photo of the paint. <a class="more" href="/ceramic-coating-snohomish-county/">Ceramic coating, from $500 &rarr;</a>'),
])
M += sec(c, alt=True)

d = head2('How it works', 'Price First, <em>Then Pick a Time</em>', "You can do it all from your phone.")
d += '\n' + steps([
 ('tag', '60 seconds', 'Get your price', "Tell the quote tool what you drive and how bad it is. It takes about 60 seconds and you'll see the exact price."),
 ('cal', 'Online', 'Pick a time', 'It shows my real openings, weekday afternoons and Saturdays. Pick one, or have me text you instead.'),
 ('plug', 'At your place', 'I come to you', 'I need a water spigot and a power outlet. You can hang out inside or leave me the keys and go.'),
 ('check', 'After the work', 'We look it over', "If I missed something, point at it and I'll get it. If something comes up in the next 3 weeks, I'll come back and touch it up free."),
])
M += sec(d)

M += sec(reviews([
 ('Mary M.', "Mikey was great to work with. My car looks better than ever. I got an interior and exterior detail. And it was the best! My favorite mobile detailer in snohomish for sure. (I've tried a lot) I definitely will be hiring Mikey again."),
 ('Rosie R.', 'Mikey gave my car a flawless shine for an amazingly good price. He was super professional, on time, and made the whole process easy. I love how my car looks and feels fresh inside and out. Definitely my go-to for monthly detailing!'),
]))

M += area('Service areas', 'Full Detail in <em>Your City</em>', 'Same price in all twelve, and no travel fee.', [
  'I come to your driveway, or to where you work.',
  "Somewhere close by that isn't on the list? Text me and ask."])

R = ' style="color:var(--red);"'
M += faq([
 ("What's the difference between a full detail and a wash?", "A wash only does the outside. With a full detail I also vacuum and steam the seats and carpets, clean the dash, vents and cup holders, and do the inside of the windows."),
 ('Do I need a full detail or just an interior?', "If the outside is fine and it's just crumbs, stains or dog hair, get the interior and save the money. If both sides need it, the full detail costs less than booking them separately."),
 ('How long does a full detail take?', "3 to 5 hours. The longer ones are bigger cars, or cars that haven't been done in a long time."),
 ('How much does a full detail cost?', "$369 for a sedan, $409 for an SUV or pickup, $449 for a van or 3-row. It's $30 or $60 more if it's really rough, and a lot of dog hair is extra. The quote tool gives you the exact number in 60 seconds."),
 ('Can I do interior + exterior on different days?', "Yes, but it costs more. On a sedan it's $448 as two visits and $369 as one."),
 ('Will every stain come out?', "I can't guarantee that. Old coffee and anything that's been baked in the sun can leave a mark. Text me a photo first and I'll tell you what I think."),
 ('Do you do paint correction or ceramic coating?', 'Yes, but they\'re separate jobs. <a href="/paint-correction-snohomish-county/"' + R + '>Paint correction</a> takes out swirls and starts at $400. <a href="/ceramic-coating-snohomish-county/"' + R + '>Ceramic coating</a> starts at $500. Text me a photo of the paint and I\'ll quote it.'),
 ('How often should I get a full detail?', '<a href="/blog/how-often-should-you-detail-your-car/"' + R + '>Every 4 to 6 months</a> is about right for most cars. If you\'d rather it never got that bad, ask me about the <a href="/car-detailing-cost-snohomish-county/"' + R + '>Clean Club</a>. I come every 4 or 8 weeks and keep it up.'),
], related=[
 ('/services/interior.html', 'Interior Detail'), ('/services/exterior.html', 'Exterior Detail'), ('/snohomish/truck-detailing.html', 'Truck detailing'),
 ('/paint-correction-snohomish-county/', 'Paint correction'), ('/ceramic-coating-snohomish-county/', 'Ceramic coating'), ('/pet-hair-removal-car-detailing/', 'Pet hair removal'),
 ('/mill-creek/ceramic-coating.html', 'Ceramic coating in Mill Creek'), ('/monroe/ceramic-coating.html', 'Ceramic coating in Monroe'), ('/blog/how-to-pick-a-mobile-detailer/', 'How to pick a detailer'),
])

A = final('Full Detail', 'See What <em>Yours Costs</em>', 'It takes about 60 seconds.',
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
