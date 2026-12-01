// Renders the after-the-job thank-you packet Louis (Trinity Exterior Co.,
// Mikey's brother) hands his customers. Five 5 x 7 in cards for an A7
// envelope, each in the look of the site it points to:
//
//   1 thank-you + review ask   trinityexteriorco.com (white, blue, Permanent Marker)
//   2 what else I clean        trinityexteriorco.com
//   3 Christmas lights         trinityexteriorco.com/lights (night blue, yellow)
//   4 permanent lighting       trinityexteriorco.com/permanent-lighting (navy, gold)
//   5 Mikey's Mobile Detailing mikeysdetailing.com (black, red, gold, Outfit)
//
//   cd print/tools && npm run packet
//   MK_OFFER='$40 off' npm run packet      (Mikey's discount, once he sets it)
//
// Without MK_OFFER, Mikey's card shows "$__ off" with a SAMPLE ribbon and the
// files are named -SAMPLE: never print those. Louis's cards use only Trinity's
// CLAUDE.md "established facts" and what his live pages say (checked
// 2026-12-01); see ../thank-you-packet/README.md for what he must check.

const { chromium } = require('playwright');
const QRCode = require('qrcode');
const jsQR = require('jsqr');
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..', '..');
const OUT = path.join(__dirname, '..', 'thank-you-packet');
const ASSETS = path.join(OUT, 'assets');
const SOCIAL = path.join(ROOT, 'social');
const fileUrl = p => 'file://' + p.split(path.sep).map(encodeURIComponent).join('/').replace(/^%2F/, '/');

// ---- Mikey: CLAUDE.md facts table ----
const MK_PHONE = '(425) 600-7897';
const MK_QR = 'https://mikeysdetailing.com/?utm_source=trinitypacket&utm_medium=print#booking';
const MK_REVIEWS = 44;
const TOWNS = ['Snohomish', 'Lake Stevens', 'Everett', 'Monroe', 'Mill Creek', 'Marysville', 'Bothell', 'Duvall', 'Mukilteo', 'Woodinville', 'Granite Falls', 'Arlington'];
const MK_OFFER = process.env.MK_OFFER || '';
const SAMPLE = !MK_OFFER;

// ---- Louis: Trinity's CLAUDE.md + his live pages, 2026-12-01 ----
// His pages all show 425-325-4152; Trinity's CLAUDE.md still lists 425-595-7758.
// Louis confirms which before printing (README).
const TR_PHONE = '425-325-4152';
const TR_REVIEWS = 34; // cleaning reviews, as of 2026-09-24. Recheck.
const TR_REVIEW_QR = 'https://share.google/9lr3SAAIuRhdXml0r'; // his "Read all reviews" link; a direct write-review link is better (README)
const TR_QR = 'https://trinityexteriorco.com/?utm_source=thankyoupacket&utm_medium=print';
const TR_LIGHTS_QR = 'https://trinityexteriorco.com/lights/?utm_source=thankyoupacket&utm_medium=print';
const TR_PERM_QR = 'https://trinityexteriorco.com/permanent-lighting/?utm_source=thankyoupacket&utm_medium=print';

const W = 5, H = 7, BLEED = 0.125, SAFE = 0.25;
const PW = W + 2 * BLEED, PH = H + 2 * BLEED, IN0 = BLEED + SAFE; // inset to the safe line

const FS = path.join(__dirname, 'node_modules', '@fontsource');
const fontFace = (name, pkg, weight) =>
  `@font-face{font-family:'${name}';src:url(${fileUrl(path.join(FS, pkg, 'files', `${pkg}-latin-${weight}-normal.woff2`))}) format('woff2');font-weight:${weight}}`;
// Placeholder now, real SVG filled in before rendering (QRCode.toString is async).
const qr = url => `@@QR ${url} @@`;
const fillQr = async html => {
  for (const m of [...html.matchAll(/@@QR (\S+) @@/g)])
    html = html.replace(m[0], await QRCode.toString(m[1], { type: 'svg', errorCorrectionLevel: 'M', margin: 0, color: { dark: '#0e0e0f', light: '#ffffff' } }));
  return html;
};
const img = f => fileUrl(f);
const logoSvg = () => fs.readFileSync(path.join(SOCIAL, 'brand', 'logo.svg'), 'utf8').replace('<svg ', '<svg class="logo" ');
const starSvg = '<svg viewBox="0 0 24 24"><path d="M12 1.8l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.9 5.6 21.4 7 14.3l-5.3-5 7.2-.9z"/></svg>';
const stars = n => `<span class="stars">${starSvg.repeat(n)}</span>`;

const CSS = `
${[400, 500, 600, 700, 800, 900].map(w => fontFace('Inter', 'inter', w)).join('')}
${[400, 600, 700, 800].map(w => fontFace('Outfit', 'outfit', w)).join('')}
${fontFace('Marker', 'permanent-marker', 400)}
${fontFace('Caveat', 'caveat', 700)}
@page{size:${PW}in ${PH}in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{position:relative;width:${PW}in;height:${PH}in;overflow:hidden;break-after:page}
.page:last-child{break-after:auto}
.safe{position:absolute;left:${IN0}in;right:${IN0}in;top:${IN0}in;bottom:${IN0}in;display:flex;flex-direction:column}
.stars{display:inline-flex;gap:1.2pt;vertical-align:-1pt}.stars svg{width:9pt;height:9pt}
.qr{flex:none;background:#fff;border-radius:5pt;padding:.06in}.qr svg{display:block;width:.95in;height:.95in}

/* ===== Trinity (homepage look) ===== */
.tr{font-family:'Inter',sans-serif;background:#fff;color:#2a2a2a;--blue:#2e3eb0;--deep:#1e2870;--soft:#f4f6fb;--tint:#eef1f9;--star:#ffb400}
.tr .stars svg{fill:var(--star)}
.tr .band{position:absolute;left:0;right:0;top:0;height:${BLEED + 1.0}in;background:linear-gradient(135deg,var(--blue),var(--deep))}
.tr .word{font-weight:900;font-size:15pt;letter-spacing:-.02em;color:#fff;line-height:1}
.tr .word small{display:block;font-weight:600;font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:#c9d0f2;margin-top:4pt}
.tr .marker{font-family:'Marker';color:var(--deep)}
.tr .foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:7.4pt;color:#4a4a4a;border-top:1pt solid #e3e6f0;padding-top:.07in}
.tr .foot b{font-weight:800;font-size:12pt;color:var(--deep);display:block}
/* card 1 */
.c1 .thanks{font-size:44pt;line-height:1;margin-top:.62in}
.c1 .lead{font-size:9.6pt;line-height:1.45;margin-top:.1in;color:#2a2a2a}
.c1 .note{margin-top:.16in;background:var(--soft);border-radius:8pt;padding:.1in .14in .04in}
.c1 .note .lbl{font-weight:800;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.c1 .note i{display:block;height:.32in;border-bottom:.8pt solid #c9cfe3}
.c1 .rev{display:flex;gap:.14in;align-items:center;margin-top:.16in;border:1.4pt solid var(--star);border-radius:9pt;padding:.1in}
.c1 .rev h3{font-weight:800;font-size:12.5pt;color:#1a1a1a;line-height:1.1}
.c1 .rev p{font-size:8.4pt;line-height:1.4;margin-top:3pt;color:#4a4a4a}
/* card 2 */
.c2 h2{font-weight:900;font-size:22pt;letter-spacing:-.03em;color:var(--deep);margin-top:.62in;line-height:1}
.c2 .photo{margin-top:.12in;height:1.6in;border-radius:8pt;overflow:hidden;position:relative}
.c2 .photo img{width:100%;height:100%;object-fit:cover;object-position:50% 60%}
.c2 .photo span{position:absolute;left:6pt;bottom:6pt;background:rgba(30,40,112,.88);color:#fff;font-size:7pt;font-weight:700;padding:2pt 6pt;border-radius:3pt}
.c2 .grid{display:grid;grid-template-columns:1fr 1fr;gap:.08in;margin-top:.12in}
.c2 .grid div{background:var(--soft);border-radius:7pt;padding:.07in .09in}
.c2 .grid b{display:block;font-weight:800;font-size:10pt;color:var(--deep)}
.c2 .grid span{display:block;font-size:7.6pt;line-height:1.35;margin-top:2pt;color:#4a4a4a}
.c2 .quote{margin-top:.12in;font-size:8.6pt;font-style:italic;line-height:1.4}
.c2 .quote em{display:block;font-style:normal;font-weight:700;font-size:7.6pt;margin-top:2pt;color:#1a1a1a}
.c2 .cta{display:flex;gap:.12in;align-items:center;margin-top:.12in;background:linear-gradient(135deg,var(--blue),var(--deep));color:#fff;border-radius:9pt;padding:.08in}
.c2 .cta h3{font-weight:800;font-size:12pt;line-height:1.1}.c2 .cta p{font-size:8pt;margin-top:2pt;color:#dfe3fa}
.c2 .cta .ph{font-weight:800;font-size:14pt;margin-top:4pt;color:#ffd36b}

/* ===== Trinity lights (/lights look) ===== */
.lt{font-family:'Inter',sans-serif;background:#1a2360;color:#fff;--y:#ffb400}
.lt .hero{position:absolute;left:0;right:0;top:0;height:${BLEED + 2.85}in}
.lt .hero img{width:100%;height:100%;object-fit:cover;object-position:50% 45%}
.lt .hero::after{content:'';position:absolute;inset:0;background:linear-gradient(rgba(26,35,96,.0) 45%,#1a2360 98%)}
.lt .eb{font-weight:800;font-size:7.4pt;letter-spacing:.18em;text-transform:uppercase;color:var(--y)}
.lt h2{font-weight:900;font-size:25pt;line-height:1;letter-spacing:-.03em;margin-top:3pt}
.lt .top{margin-top:2.35in}
.lt ul{list-style:none;margin-top:.12in;display:grid;gap:4pt}
.lt li{font-size:9pt;line-height:1.3;padding-left:14pt;position:relative;color:#e6e9f7}
.lt li::before{content:'';position:absolute;left:0;top:3.5pt;width:7pt;height:7pt;border-radius:50%;background:var(--y);box-shadow:0 0 6pt var(--y)}
.lt .who{margin-top:.1in;font-size:8.6pt;font-weight:600;color:#fff}
.lt .price{margin-top:.14in;display:flex;align-items:baseline;gap:8pt}
.lt .price b{font-weight:900;font-size:24pt;color:var(--y)}
.lt .price span{font-size:8pt;line-height:1.35;color:#c9d0f2}
.lt .cta{margin-top:auto;display:flex;gap:.12in;align-items:center;background:var(--y);color:#231a02;border-radius:9pt;padding:.08in}
.lt .cta h3{font-weight:900;font-size:12.5pt;line-height:1.1}.lt .cta p{font-size:8pt;font-weight:600;margin-top:3pt}
.lt .cta .ph{font-weight:900;font-size:14pt;margin-top:3pt}

/* ===== Trinity Permanent Lighting (/permanent-lighting look) ===== */
.pl{font-family:'Inter',system-ui,sans-serif;background:#0c1423;color:#f5f7fc;--g:#f3c96b;--line:#293a50}
.pl .glow{position:absolute;inset:0;background:radial-gradient(ellipse at 90% 0%,#193f5a 0%,transparent 55%)}
.pl .wm{font-weight:900;font-size:12pt;letter-spacing:-.03em;line-height:1}
.pl .wm span{display:block;font-size:6.6pt;letter-spacing:.15em;text-transform:uppercase;color:#b4c6e0;margin-top:3pt;font-weight:600}
.pl .art{margin-top:.16in;height:1.1in;border:1pt solid #324862;border-radius:12pt;background:linear-gradient(135deg,#18283f,#0c1423);position:relative;overflow:hidden}
.pl .art svg{position:absolute;inset:0;width:100%;height:100%}
.pl .eb{margin-top:.16in;font-weight:800;font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:var(--g)}
.pl h2{font-weight:800;font-size:23pt;line-height:1.04;letter-spacing:-.045em;margin-top:4pt}
.pl h2 em{font-style:normal;color:var(--g)}
.pl .lead{font-size:8.8pt;line-height:1.5;color:#c4d0e0;margin-top:.08in}
.pl .steps{display:grid;gap:.06in;margin-top:.12in}
.pl .steps div{border:1pt solid var(--line);background:#142137;border-radius:8pt;padding:.06in .1in}
.pl .steps b{font-size:9.4pt;font-weight:800}.pl .steps span{display:block;font-size:7.8pt;color:#c4d0e0;margin-top:1pt}
.pl .cta{margin-top:.12in;display:flex;gap:.12in;align-items:center;border:1pt solid #394a62;background:#142137;border-radius:10pt;padding:.08in}
.pl .cta h3{font-weight:800;font-size:12pt;line-height:1.1}.pl .cta p{font-size:7.8pt;color:#c4d0e0;margin-top:2pt}
.pl .cta .ph{font-weight:800;font-size:14pt;color:var(--g);margin-top:3pt}
.pl .fine{font-size:5.8pt;line-height:1.35;color:#8193ad;margin-top:auto;padding-top:.06in}

/* ===== Mikey (mikeysdetailing.com look) ===== */
.mk{font-family:'Outfit',sans-serif;background:#0a0a0a;color:#fff;--red:#C8102E;--gold:#C9A24B;--gold2:#E4CD8B;--muted:#c2c2c2;--dim:#9a9a9a;--line:rgba(201,162,75,.34)}
.mk .stars svg{fill:var(--gold)}
.mk .head{display:flex;justify-content:space-between;align-items:center}
.mk .logo{width:1.55in;height:auto}
.mk .bro{font-family:'Caveat';font-weight:700;font-size:17pt;line-height:1;color:var(--gold2);text-align:right}
.mk h2{font-weight:800;font-size:22pt;line-height:1.02;letter-spacing:-.02em;margin-top:.12in}
.mk h2 em{font-style:normal;color:var(--red)}
.mk .ba{display:flex;gap:.04in;margin-top:.1in;height:1.32in;border-radius:8pt;overflow:hidden}
.mk .ba div{flex:1;position:relative}.mk .ba img{width:100%;height:100%;object-fit:cover;object-position:50% 62%}
.mk .ba span{position:absolute;left:5pt;top:5pt;font-weight:800;font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;padding:2pt 5pt;border-radius:3pt;background:rgba(10,10,10,.85)}
.mk .ba .a span{background:var(--red)}
.mk .offer{position:relative;margin-top:.12in;border:1.3pt solid var(--gold);border-radius:9pt;padding:.08in .12in;background:linear-gradient(135deg,rgba(201,162,75,.16),rgba(201,162,75,.04))}
.mk .offer .when{font-weight:800;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
.mk .offer .amt{font-weight:800;font-size:23pt;line-height:1;margin-top:2pt}
.mk .offer .amt em{font-style:normal;color:var(--red)}
.mk .offer p{font-size:8pt;color:var(--muted);margin-top:2pt}
.mk .sample{position:absolute;right:.05in;top:-.08in;background:#ff00aa;color:#fff;font-weight:800;font-size:7pt;letter-spacing:.1em;padding:2pt 6pt;border-radius:3pt;transform:rotate(4deg)}
.mk .facts{display:flex;gap:.07in;margin-top:.1in}
.mk .facts div{flex:1;border:1pt solid var(--line);border-radius:6pt;padding:.05in .06in;background:rgba(201,162,75,.07)}
.mk .facts b{display:block;font-weight:800;font-size:12pt;line-height:1}
.mk .facts span{display:block;font-size:6pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--dim);margin-top:2pt}
.mk .need{font-size:7.8pt;line-height:1.38;color:var(--muted);margin-top:.09in}.mk .need b{color:#fff}
.mk .cta{margin-top:auto;display:flex;gap:.12in;align-items:center;background:linear-gradient(135deg,#d81232,#a00c24);border-radius:9pt;padding:.08in}
.mk .cta h3{font-weight:800;font-size:12.5pt;line-height:1.05}
.mk .cta .or{font-size:6.6pt;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--gold2);margin-top:4pt}
.mk .cta .ph{font-weight:800;font-size:15pt;line-height:1;margin-top:1pt;white-space:nowrap}
.mk .cta .url{font-size:7.4pt;opacity:.9;margin-top:2pt}
.mk .towns{font-size:6.3pt;line-height:1.35;color:#8a8a8a;margin-top:.06in}
`;

const trFoot = `<div class="foot"><div><b>${TR_PHONE}</b>Call or text Louis</div><div style="text-align:right">trinityexteriorco.com<br>Licensed, bonded and insured</div></div>`;
const band = `<div class="band"></div>`;
const word = `<div class="word">Trinity Exterior Co.<small>Louis does the work himself</small></div>`;

const card1 = `<div class="page tr c1">${band}<div class="safe">
  ${word}
  <div class="marker thanks">Thank you.</div>
  <div class="lead">Thanks for having me out. In here is the other work I do, my permanent lighting, and a card from my brother Mikey, who details cars in your driveway.</div>
  <div class="note"><div class="lbl">A note from Louis</div><i></i><i></i><i></i><i></i><i></i></div>
  <div class="rev"><div class="qr">${qr(TR_REVIEW_QR)}</div><div>
    <h3>${stars(5)}<br>Got a minute for a review?</h3>
    <p>I'm one guy doing the work myself. A Google review is how the next neighbor finds me. Scan to leave one.</p></div></div>
  ${trFoot}</div></div>`;

const card2 = `<div class="page tr c2">${band}<div class="safe">
  ${word}
  <h2>What else I clean</h2>
  <div class="photo"><img src="${img(path.join(ASSETS, 'roof-job.webp'))}"><span>A roof I cleaned</span></div>
  <div class="grid">
    <div><b>Windows</b><span>Tell me which windows, screens or inside glass. Your quote spells out the scope.</span></div>
    <div><b>Gutters</b><span>Debris, or water spilling over the edge? Tell me where.</span></div>
    <div><b>Roofs</b><span>Moss, staining or debris you can see from the street.</span></div>
    <div><b>Pressure washing</b><span>Driveways, walkways, siding, decks and patios.</span></div>
  </div>
  <div class="quote">${stars(5)} "Louis always arrives on time and explains thoroughly what work he'll perform."<em>Diane Panteleakos · 5.0 across ${TR_REVIEWS} Google reviews</em></div>
  <div class="cta"><div class="qr">${qr(TR_QR)}</div><div><h3>Scan for a free quote</h3><p>Or call or text Louis</p><div class="ph">${TR_PHONE}</div></div></div>
  </div></div>`;

const card3 = `<div class="page lt"><div class="hero"><img src="${img(path.join(ASSETS, 'trinity-roofline.webp'))}"></div><div class="safe">
  <div class="top"><div class="eb">Christmas light installation</div><h2>This year, skip the ladder.</h2></div>
  <ul>
    <li>Commercial-grade LEDs, supplied and custom-cut to your roofline</li>
    <li>Hung on clips. No nails, no staples</li>
    <li>Mid-season repairs free</li>
    <li>Takedown and off-season storage included</li>
  </ul>
  <div class="who">Louis hangs them himself. Licensed, bonded and insured.</div>
  <div class="price"><b>From $600</b><span>Rooflines $5 to $8 a foot one story,<br>$7 to $10 a foot two stories</span></div>
  <div class="cta"><div class="qr">${qr(TR_LIGHTS_QR)}</div><div><h3>Scan for your lighting quote</h3><p>Or call or text Louis</p><div class="ph">${TR_PHONE}</div></div></div>
  </div></div>`;

const roofArt = `<svg viewBox="0 0 400 140" preserveAspectRatio="none"><defs><filter id="g"><feGaussianBlur stdDeviation="3"/></filter></defs>
  <path d="M30 118 L140 50 L200 82 L270 34 L372 104" fill="none" stroke="#f3c96b" stroke-width="6" stroke-dasharray="0.1 13" stroke-linecap="round" filter="url(#g)" opacity=".8"/>
  <path d="M30 118 L140 50 L200 82 L270 34 L372 104" fill="none" stroke="#fff3cf" stroke-width="4" stroke-dasharray="0.1 13" stroke-linecap="round"/></svg>`;

const card4 = `<div class="page pl"><div class="glow"></div><div class="safe">
  <div class="wm">TRINITY PERMANENT LIGHTING<span>By Trinity Exterior Co.</span></div>
  <div class="art">${roofArt}</div>
  <div class="eb">Snohomish County · Seattle Eastside · North Seattle</div>
  <h2>Permanent outdoor lighting.<br><em>Beautifully installed.</em></h2>
  <div class="lead">Govee permanent outdoor lighting, installed for a clean roofline, careful cable routing and a polished finish.</div>
  <div class="steps">
    <div><b>Plan the roofline</b><span>Eaves, peaks, outlets and the layout, before anything goes up.</span></div>
    <div><b>Install with care</b><span>Mounting, straight lines, transitions and cable routing.</span></div>
    <div><b>Test and hand off</b><span>We go over the finished install and how it works, together.</span></div>
  </div>
  <div class="cta"><div class="qr">${qr(TR_PERM_QR)}</div><div><h3>Get an installation estimate</h3><p>Or call or text</p><div class="ph">${TR_PHONE}</div></div></div>
  <div class="fine">Trinity Permanent Lighting is a service brand of Trinity Exterior Co. Govee is a third-party product brand; no official affiliation or authorization is claimed.</div>
  </div></div>`;

const card5 = `<div class="page mk"><div class="safe">
  <div class="head">${logoSvg()}<div class="bro">My brother<br>Louis sent you</div></div>
  <h2>Your car, detailed right in <em>your driveway.</em></h2>
  <div class="ba"><div class="b"><img src="${img(path.join(SOCIAL, 'photos', 'backseat-before.jpg'))}"><span>Before</span></div><div class="a"><img src="${img(path.join(SOCIAL, 'photos', 'backseat-after.jpg'))}"><span>After</span></div></div>
  <div class="offer">${SAMPLE ? '<div class="sample">SAMPLE · MIKEY SETS THIS</div>' : ''}
    <div class="when">For Louis's customers</div>
    <div class="amt"><em>${SAMPLE ? '$__ off' : MK_OFFER}</em> your first detail</div>
    <p>Mention this card when you book. You don't pay until you love it.</p></div>
  <div class="facts"><div><b>5.0 <i style="font-style:normal;color:var(--gold);font-size:10pt">&#9733;</i></b><span>${MK_REVIEWS} Google reviews</span></div><div><b>300+</b><span>Cars detailed</span></div><div><b>2021</b><span>Detailing since</span></div></div>
  <div class="need">I bring the tools and products. <b>You provide an outdoor spigot and an outlet</b>, which is how I keep prices low. Pay after the work: cash, check, Venmo or Zelle.</div>
  <div class="cta"><div class="qr">${qr(MK_QR)}</div><div><h3>See your exact price in 60 seconds</h3><div class="or">Or call or text Mikey</div><div class="ph">${MK_PHONE}</div><div class="url">mikeysdetailing.com</div></div></div>
  <div class="towns">${TOWNS.join(' · ')}</div>
  </div></div>`;

const CARDS = [['1-thank-you', card1], ['2-cleaning', card2], ['3-christmas-lights', card3], ['4-permanent-lighting', card4], ['5-mikeys-detailing', card5]];

(async () => {
  // Louis's roof photo is a 640 px web copy; resample so it prints smooth (README: send the original).
  await sharp(path.join(ASSETS, 'unnamed-1.webp')).resize({ width: 1400, kernel: 'lanczos3' }).webp({ quality: 92 }).toFile(path.join(ASSETS, 'roof-job.webp'));

  const all = CARDS.map(c => c[1]).join('\n');
  // Copy checks: the house rules for both repos.
  const text = all.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
  const mkText = card5.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
  for (const [src, re, why] of [[text, /—|&mdash;/, 'an em dash'], [text, /timer/i, 'timers (Trinity: known false)'],
    [mkText, /licensed|insured/i, 'licensed/insured on Mikey\'s card (he is neither)']]) {
    const hit = src.match(re);
    if (hit) { console.error(`STOP: copy has ${why}: "${hit[0]}"`); process.exit(1); }
  }
  for (const bad of [/peace of mind|crystal clear|reach out|proudly|like-new/i, /\bwe come to you\b|Get Your/]) {
    const m = text.match(bad); if (m) { console.error(`STOP: banned phrase "${m[0]}"`); process.exit(1); }
  }

  const browser = await chromium.launch(fs.existsSync('/opt/pw-browsers/chromium') ? { executablePath: '/opt/pw-browsers/chromium' } : {});
  const page = await browser.newPage({ viewport: { width: Math.round(PW * 96), height: Math.round(PH * 96) }, deviceScaleFactor: 300 / 96 });
  const sfx = SAMPLE ? '-SAMPLE' : '';
  fs.mkdirSync(path.join(OUT, 'print-files'), { recursive: true });
  const previews = [];
  for (const [name, html] of CARDS) {
    // Load from a file: an about:blank page can't read the file:// fonts and photos.
    const tmp = path.join(OUT, '.render.html');
    fs.writeFileSync(tmp, `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${await fillQr(html)}</body></html>`);
    await page.goto(fileUrl(tmp), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    // Overflow check: nothing may spill past the safe area.
    const spill = await page.evaluate(() => {
      const s = document.querySelector('.safe'); const r = s.getBoundingClientRect(); const bad = [];
      for (const el of s.querySelectorAll('*')) { const b = el.getBoundingClientRect(); if (b.width && (b.bottom > r.bottom + 1 || b.right > r.right + 1)) bad.push(el.className || el.tagName); }
      return { bad: bad.slice(0, 5), over: s.scrollHeight - s.clientHeight };
    });
    if (spill.over > 1 || spill.bad.length) { console.error(`STOP: ${name} spills out of the safe area`, spill); process.exit(1); }
    const fname = name === '5-mikeys-detailing' ? `${name}${sfx}` : name;
    await page.pdf({ path: path.join(OUT, 'print-files', `${fname}.pdf`), width: `${PW}in`, height: `${PH}in`, printBackground: true });
    const buf = await page.screenshot({ type: 'png' });
    // QR must decode from the rendered card.
    const q = await page.evaluate(() => { const r = document.querySelector('.qr').getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; });
    const k = 300 / 96, pad = 20;
    const { data, info } = await sharp(buf).extract({ left: Math.max(0, Math.round(q.x * k) - pad), top: Math.max(0, Math.round(q.y * k) - pad), width: Math.round(q.w * k) + 2 * pad, height: Math.round(q.h * k) + 2 * pad })
      .flatten({ background: '#fff' }).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
    const got = jsQR(new Uint8ClampedArray(data), info.width, info.height);
    if (!got) { await sharp(buf).toFile(path.join(OUT, '.debug.png')); console.error(`STOP: QR on ${name} does not decode`); process.exit(1); }
    const b = Math.round(BLEED * 300);
    const prev = path.join(OUT, `preview-${fname}.jpg`);
    await sharp(buf).extract({ left: b, top: b, width: W * 300, height: H * 300 }).jpeg({ quality: 88 }).toFile(prev);
    previews.push(prev);
    console.log(`ok ${fname}  QR -> ${got.data}`);
  }
  await browser.close();
  fs.rmSync(path.join(OUT, '.render.html'), { force: true }); fs.rmSync(path.join(OUT, '.debug.png'), { force: true });

  // One sheet with all five, for looking at.
  const tw = 700, th = Math.round(tw * H / W), gap = 40;
  const tiles = await Promise.all(previews.map(p => sharp(p).resize({ width: tw }).toBuffer()));
  await sharp({ create: { width: tw * 5 + gap * 6, height: th + gap * 2, channels: 3, background: '#d9d6d0' } })
    .composite(tiles.map((t, i) => ({ input: t, left: gap + i * (tw + gap), top: gap })))
    .jpeg({ quality: 86 }).toFile(path.join(OUT, `mockup-all-five${sfx}.jpg`));
  console.log('done');
})();
