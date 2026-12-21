import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *

H = hero(
  h1='Mobile Interior Car Detailing in Snohomish County',
  headline='Crumbs, Stains, Dog&nbsp;Hair. Out of Your&nbsp;Car. <span>Interior Detail.</span>',
  lede="I come to your house, vacuum it, steam the seats and carpet, and clean the leather, dash, vents and cup holders. A basic one takes about 90 minutes.",
  cta='Get My Exact Price', cta_href='#booking',
  note='Pick your size, answer two questions, and the calculator shows your price in 60 seconds. You pay after the work, never a deposit.',
  pills=[('Sedan', '$249'), ('SUV or pickup', '$289'), ('Van or 3-row', '$329')], pills_label='Interior Detail prices',
  img640='/images/job-lexus-interior-640.webp', img1200='/images/job-lexus-interior-1200.webp', w=1200, h=900,
  alt="Tan leather seats, console and dash of a Lexus SUV after Mikey\'s interior detail",
  cap='Tan leather shows everything. <b>This Lexus is one of mine.</b>')

M = answer('Who does interior car detailing in Snohomish County?',
  "I do. I\'m Mikey, of Mikey\'s Mobile Detailing in Snohomish, WA, and I clean interiors in your driveway in twelve towns from Arlington to Woodinville. An Interior Detail is <strong>$249</strong> for a sedan, <strong>$289</strong> for an SUV or pickup and <strong>$329</strong> for a van or 3-row: vacuum, steam on the seats and carpet, leather, dash and trim, and door jambs. It takes about 90 minutes, or 2 to 4 hours with extraction or pet hair.")

incl = [
 ('Vacuum, and down in the cracks', 'Seats, carpets, under the seats, the cracks beside them, and the trunk.'),
 ('Steam on the seats and carpet', "Gets the ground-in dirt a vacuum leaves behind."),
 ('Leather cleaned', 'The seams too. If you don\'t have leather, skip this one.'),
 ('Dash, console and door panels', 'Wiped down, and I don\'t leave it greasy.'),
 ('Vents, cup holders and door pockets', 'Where the sticky stuff ends up.'),
 ('Floor mats pulled and cleaned', 'Out of the car, cleaned, dried and put back.'),
 ('Inside glass', 'Windshield, windows and mirrors.'),
 ('Door jambs', "The dirty edge you see when you open the door."),
]
s = head2("What\'s in it", "What I Do <em>Inside</em>", "All of this is in the price.")
s += '\n    <ul class="incl">\n' + ''.join('      <li>%s<span><b>%s</b><span>%s</span></span></li>\n' % (CHECK, a, b) for a, b in incl) + '    </ul>\n'
s += ('    <div class="extras">\n      <h3>Extras, only if you want them</h3>\n      <ul>\n'
      '        <li><span>Carpet shampoo<small>If the carpet\'s really had it.</small></span><b>$20</b></li>\n'
      '        <li><span>RainX Anti-Fog on the inside glass<small>Helps the windshield stay clear on wet mornings.</small></span><b>$30</b></li>\n'
      '        <li><span><a href="/pet-hair-removal-car-detailing/">Heavy pet hair removal</a><small>If it won\'t vacuum out.</small></span><b>$50 to $80</b></li>\n'
      '      </ul>\n    </div>')
M += sec(s)

M += sizepicker('interior', (249, 289, 329), 'Your price', 'Pick Your Size. <em>See Your Price.</em>',
  "Tap your vehicle. The calculator opens with the Interior Detail already picked, asks what shape the car is in, and shows your exact price.",
  "A car that <b>needs work</b> adds $30 and a <b>war zone</b> adds $60. No judgment, I\'ve seen it all. After the price you can pick a time online or have me text you the quote. "
  "Outside needs it too? A <a href=\"/services/\">Full Detail</a> is $369 to $449. On a sedan that\'s $79 less than booking the two separately.")

ba = head2('Before and after', 'Same Car, <em>Same Angle</em>', "These are my jobs.")
ba += '''
    <div class="ba">
      <figure>
        <div class="pair">
          <div><img src="/images/job-backseat-before-640.webp" width="640" height="912" alt="Back seat of an Acura MDX before an interior detail, with crumbs, wrappers and a dried spill on the leather" loading="lazy" decoding="async"><span>Before</span></div>
          <div><img src="/images/job-backseat-after-640.webp" width="640" height="912" alt="The same Acura MDX back seat after the interior detail, clean black leather and clear floor" loading="lazy" decoding="async"><span>After</span></div>
        </div>
        <figcaption><b>Acura MDX, back seat.</b> Crumbs, wrappers and a dried spill across the leather.</figcaption>
      </figure>
      <figure>
        <div class="pair">
          <div><img src="/images/job-cargo-before-640.webp" width="640" height="485" style="aspect-ratio:4/3" alt="Cargo area of an Acura MDX before cleaning, full of bags, boxes and loose trash" loading="lazy" decoding="async"><span>Before</span></div>
          <div><img src="/images/job-cargo-after-640.webp" width="640" height="485" style="aspect-ratio:4/3" alt="The same Acura MDX cargo area after cleaning, empty with a clean rubber mat" loading="lazy" decoding="async"><span>After</span></div>
        </div>
        <figcaption><b>Same MDX, cargo area.</b> Emptied, vacuumed, mat cleaned.</figcaption>
      </figure>
      <figure class="one">
        <img src="/images/job-steering-wheel-before-after-640.webp" srcset="/images/job-steering-wheel-before-after-640.webp 640w, /images/job-steering-wheel-before-after-1200.webp 1200w" sizes="(max-width:860px) 100vw, 540px" width="1200" height="883" alt="A Honda steering wheel side by side: covered in spots of mold on the left, clean on the right" loading="lazy" decoding="async">
        <figcaption><b>Honda steering wheel.</b> Left is how I found it, right is how I left it.</figcaption>
      </figure>
      <figure class="one">
        <img src="/images/job-rav4-cargo-before-after-640.webp" srcset="/images/job-rav4-cargo-before-after-640.webp 640w, /images/job-rav4-cargo-before-after-1200.webp 1200w" sizes="(max-width:860px) 100vw, 540px" width="1200" height="557" alt="Toyota RAV4 cargo mat side by side: caked in dried mud on the left, clean black rubber on the right" loading="lazy" decoding="async">
        <figcaption><b>Toyota RAV4, cargo mat.</b> Dried mud on the left, the same mat on the right.</figcaption>
      </figure>
    </div>'''
M += sec(ba)

c = head2('Common messes', "What Happened <em>in There?</em>", "Whatever it was, it\'s fine. I\'ve seen it all. Here\'s what you can do about it tonight.")
c += '\n' + cards([
 ('kid', 'Kids and car seats', 'Crumbs in the seat cracks, melted snacks, the milk smell. <a class="more" href="/blog/how-to-clean-a-car-after-kids/">Cleaning up after kids &rarr;</a>'),
 ('paw', 'Dog hair', 'It takes me a few passes to get it out of the carpet. <a class="more" href="/pet-hair-removal-car-detailing/">Pet hair removal &rarr;</a>'),
 ('cup', 'Coffee and spills', 'Blot it, don\'t scrub it. If it\'s been there for years I can\'t guarantee it all comes up, but I can sure as heck try. <a class="more" href="/blog/how-to-get-coffee-stains-out-of-car-seats/">Coffee stains &rarr;</a>'),
 ('wind', 'A smell that keeps coming back', 'Something in there is making it. I find that and clean it instead of spraying over it. <a class="more" href="/blog/why-your-car-smells-bad/">Why your car smells &rarr;</a>'),
])
M += sec(c, alt=True)

t = head2('How long', 'About <em>90 Minutes</em>', "Longer if there are stains or a lot of dog hair. You don\'t have to be home.")
t += '''
    <div class="times">
      <div><span>Basic interior</span><b>About 90 min</b><p>A car in normal everyday shape.</p></div>
      <div><span>Extraction or pet hair</span><b>2&ndash;4 hrs</b><p>Stains pulled from the carpet, embedded pet hair, kid spills, a smoker\'s car.</p></div>
    </div>
    <p class="cc-fine"><a href="/how-long-does-car-detailing-take/" style="color:#ddd">How long every kind of detail takes</a></p>'''
M += sec(t)

d = head2('The day of', 'How It <em>Goes</em>', "You don\'t have to drive it anywhere.")
d += '\n' + steps([
 ('tag', '60 seconds', 'Get your price', 'Pick your size above and answer two questions. The number you see is the number you pay.'),
 ('cal', 'Online', 'Pick a time', 'The calculator shows my real openings: weekday afternoons and Saturdays. Or have me text you the quote.'),
 ('plug', 'At your place', 'I pull up', 'All I need is an outdoor spigot and a power outlet I can reach. I bring the rest.'),
 ('wallet', 'After the work', 'Walk around, then pay', 'We look it over together and I fix anything you point at. Then cash, check, Venmo or Zelle.'),
])
M += sec(d, alt=True)

M += sec(reviews([
 ('Matt M.', 'Mikey&rsquo;s Mobile Detailing was exactly what we needed and above and beyond what we were expecting!! With two kids in car seats, we had things stuck in those seats that were half-eaten and melted! Mikey has provided us with what seems like a brand new vehicle and allowed us to finally see the floor mats!! I whole-heartedly recommend him for any of your detailing needs!!'),
 ('Kathryn M.', 'Amazing job! Mikey is very professional and thorough. I have two young kids so my car gets quite messy! Very pleased and highly recommend to anyone and everyone!'),
]))

g = head2('The work', "Interiors I\'ve <em>Cleaned</em>", "I took these when I finished.")
g += '\n' + gallery([
 ('/images/job-etron-dash-640.webp', '/images/job-etron-dash-1200.webp', 1200, 900, 'Audi e-tron dash, console and cream cloth seats after an interior detail', 'Audi e-tron'),
 ('/images/job-escalade-interior-640.webp', None, 640, 480, 'Cadillac Escalade steering wheel, curved dash screen and tan quilted leather after an interior detail', 'Cadillac Escalade'),
 ('/images/job-volvo-interior-640.webp', None, 640, 480, 'Volvo XC40 dash, console and floor mats after an interior detail', 'Volvo XC40'),
 ('/images/job-corolla-interior-640.webp', None, 640, 480, 'Toyota Corolla dash and front seats with red and black seat covers after an interior detail', 'Toyota Corolla'),
 ('/images/job-wrangler-interior-640.webp', None, 640, 480, 'Jeep Wrangler steering wheel, dash and rubber floor mat after an interior detail', 'Jeep Wrangler'),
])
M += sec(g, alt=True)

M += area('Where I work', 'Twelve Towns, <em>Same Price</em>', 'I detail interiors at homes and workplaces in all twelve towns I serve.', [
  'Same price in every one of them, no travel fee.',
  "Somewhere close by that isn\'t on the list? Text me and ask."])

M += faq([
 ('How much does interior car detailing cost in Snohomish?', 'An Interior Detail is $249 for a sedan, $289 for an SUV or pickup and $329 for a van or 3-row. A car that needs work adds $30 and a war zone adds $60. Pick your size on this page and the calculator gives you the exact number, or see the <a href="/car-detailing-cost-snohomish-county/" style="color:var(--red);">full pricing breakdown</a>.'),
 ('How long does an interior detail take?', 'A basic interior takes about 90 minutes. Stain extraction, heavy pet hair, kid messes or a smoker\'s car take it to 2-4 hours. <a href="/how-long-does-car-detailing-take/" style="color:var(--red);">See the full time breakdown</a>.'),
 ('Do I need to be home during the service?', "Nope. Leave me the keys and go to work. I\'ll text you when it\'s done, and you can look it over when you get back."),
 ('Do you need water and power for an interior?', "Yes. I need an outdoor water spigot and a power outlet I can reach. Using yours is how I keep my prices where they are. If you really don\'t have one, tell me when you book: I can bring water and power if I have to."),
 ('Should I empty my car before you arrive?', 'Grab your stuff, and take the car seats out if you can. Don\'t clean it, though. That\'s my job.'),
 ('Will steam cleaning damage my upholstery or leather?', 'No. I turn the heat down for anything delicate, and I go easy on leather.'),
 ('Do you remove pet hair?', 'A little bit comes out with the regular vacuum. If it\'s worked into the carpet, that\'s <a href="/pet-hair-removal-car-detailing/" style="color:var(--red);">pet hair removal</a> and it\'s $50 to $80 more, because it takes a few passes.'),
 ('Someone got sick in the car. Can you deal with that?', 'Yes. Blot up what you can, keep the windows cracked and text me. The smell lives in the carpet and the padding under it, so that\'s what I clean.'),
 ('When and how do I pay?', "You pay when I\'m done and you\'re happy with it, not before. I take cash, check, Venmo or Zelle. No cards right now."),
 ('What if it rains?', "I have a canopy, so a little rain is fine. If it\'s pouring I\'ll text you and we\'ll move it. There\'s no fee for that."),
 ("What if I\'m not happy with the result?", "We walk around it together when I\'m done, and I fix anything you point at. If something comes up in the next 3 weeks, I come back and touch it up free. Still not right? Full refund."),
], related=[
 ('/services/', 'Full Detail, inside and out'), ('/services/exterior.html', 'Exterior Detail'), ('/pet-hair-removal-car-detailing/', 'Pet hair removal'),
 ('/blog/how-to-clean-inside-of-windshield/', 'Cleaning the inside of a windshield'), ('/car-detailing-cost-snohomish-county/', 'What detailing costs here'), ('/reviews/', 'All my reviews'),
])

A = final('Interior Detail', 'Ready When <em class="nw">You Are</em>', 'Pick your size and see your exact price in 60 seconds. Then pick a time online, or have me text you the quote.',
          'Get My Exact Price', '#booking', ['Pay after the work', 'No deposit', 'Your driveway', 'Same detailer every time'])

page(path='services/interior.html',
     title="Interior Car Detailing in Snohomish, WA | Mikey\'s Mobile Detailing",
     desc="Mobile interior car detailing in Snohomish, WA. Vacuum, steam clean, leather, dashboard. From $249, I come to your driveway. Get a quote.",
     ogdesc="Inside-only deep clean in your driveway. Sedan $249, SUV or pickup $289, van or 3-row $329. Twelve towns around Snohomish.",
     crumbs=[('Services', SITE + '/services/'), ('Interior Car Detailing in Snohomish, WA', SITE + '/services/interior.html')],
     comment='Interior Detail page, rebuilt 2026-11-16 to the ceramic page\'s standard: real photos of his own jobs, price by size up top, and its own way into the quote calculator (the size picker)',
     hero=H, main=M, after_main=A,
     footer_line='Interior, exterior and full detailing in twelve towns, Arlington down to Bothell. Based in Snohomish, WA.')
finish()
