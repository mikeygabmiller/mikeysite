// Renders the Christmas card Mikey mails to his customers: a flat 5 x 7 in
// card for an A7 envelope, and a letter sheet that prints it at home as a
// folded card.
//
//   cd print/tools && npm install && npm run xmas
//
// Output lands in print/christmas-card/:
//   print-files/5x7/front.pdf, back.pdf   one side each, trim + 0.125 in bleed,
//                                         for a printer's 5x7 flat card
//   print-files/letter/fold.pdf           front and back side by side on one
//                                         11 x 8.5 sheet, printed one side:
//                                         cut on the marks, fold in the middle
//   preview-front.png, preview-back.png, preview-fold.png, mockup.png
//
// A Christmas card is one more copy of the facts table in CLAUDE.md (the
// phone, first person, no em dash), and it's a thank-you, not an ad:
//   - no price, no offer, no review count, no QR to the calculator
//   - no "licensed" or "insured" (he is neither)
//   - room on the back for a line in his own handwriting and his signature
//     (Mikey, 2026-12-07: he signs every card himself, so none is printed)
//   - Luke 2:14 (Douay-Rheims), small and quiet at the top: Mikey asked for
//     a traditional Catholic line in English that doesn't stand out

const { chromium } = require('playwright');
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..', '..');
const OUT = path.join(__dirname, '..', 'christmas-card');
const BRAND = path.join(ROOT, 'social', 'brand', 'logo-final');
// The logo truck, untouched, with a Christmas tree behind its roof. The tree
// (and its star) is the only AI-made part: cut from a Canva AI image on
// 2026-12-07 and placed behind social/brand/logo-final/transparent-png/icon.png,
// so the truck, grille and foam are the real logo pixel for pixel.
const TRUCK = path.join(OUT, 'assets', 'truck-tree.png');
const NATIVITY = process.env.NATIVITY || path.join(OUT, 'assets', 'nativity.jpg');
// The scene's frame takes the picture's own shape (ART_ASPECT, width/height),
// sized so it stays about 4.6 in tall. The default trims the supplied image's
// dark rafters and straw a little.
const ART_ASPECT = process.env.ART_ASPECT || '456/688';
const ART_W = Math.min(3.3, 4.6 * eval(ART_ASPECT)).toFixed(3);
// FRONT_ONLY=/some/file.png renders just the front preview there (for
// comparing pictures) and writes nothing else.
const FRONT_ONLY = process.env.FRONT_ONLY || '';
// FRONT_STYLE: 'line' (gold line drawing on navy, the default since
// 2026-12-07), 'line-cream' (the same drawing in red on cream) or 'picture'
// (the framed nativity image).
const FRONT_STYLE = process.env.FRONT_STYLE || 'picture';
// 'silhouette' is the same scene drawn solid, and 'logo' drops the scene for
// the truck and tree, big.
// LOGO_THEME colours the logo front: navy, green, cream, red, snow (black
// with falling snow). LOGO_TOP=1 puts Merry Christmas above the truck.
const LOGO_THEME = process.env.LOGO_THEME || 'navy';
// ARCH=1 gives the picture a church-window arch.
const ARCH = (process.env.ARCH || '1') === '1';
// PIC_BG: what fills the card around the picture. blur (the picture itself,
// blurred), stars, navy, green, damask (a faint gold pattern on burgundy).
const PIC_BG = process.env.PIC_BG || 'stars';
const stars = (y0 = 0.68, y1 = 0.92) => '<div class="stars">' + Array.from({ length: 220 }, () => {
  const big = rnd() < 0.06, r = big ? 0.1 : 0.01 + rnd() * 0.025;
  const sx = rnd(), sy = rnd();
  // stars stay off the words
  if (sx > 0.08 && sx < 0.92 && sy > y0 && sy < y1) return '';
  return big ? `<b style="left:${(sx * 100).toFixed(1)}%;top:${(sy * 100).toFixed(1)}%">&#10022;</b>`
    : `<i style="left:${(sx * 100).toFixed(1)}%;top:${(sy * 100).toFixed(1)}%;width:${r.toFixed(3)}in;height:${r.toFixed(3)}in;opacity:${(0.25 + rnd() * 0.65).toFixed(2)}"></i>`;
}).join('') + '</div>';
// SIG: 'logo' (his normal side-by-side logo, the default and Mikey's pick on
// 2026-12-07) or 'tree' (the truck with the tree beside FROM MIKEY'S...).
const SIG = process.env.SIG || 'logo';
const HLOGO = path.join(BRAND, 'transparent-png', 'horizontal-dark.png');
const LOGO_TOP = process.env.LOGO_TOP === '1';
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
// Snow stays off the words, so no flake reads as a dot on a letter.
const snow = () => '<div class="snow">' + Array.from({ length: 160 }, () => {
  const r = (0.012 + rnd() * 0.035).toFixed(3), x = rnd() * 100, y = rnd() * 100;
  if (x > 12 && x < 88 && y > 70 && y < 92) return '';
  return `<i style="left:${x.toFixed(1)}%;top:${y.toFixed(1)}%;width:${r}in;height:${r}in;opacity:${(0.3 + rnd() * 0.6).toFixed(2)}"></i>`;
}).join('') + '</div>';
const LINE_ART = fs.readFileSync(path.join(OUT, 'assets', FRONT_STYLE === 'silhouette' ? 'nativity-silhouette.svg' : 'nativity-line.svg'), 'utf8');
const fileUrl = p => 'file://' + p.split(path.sep).map(encodeURIComponent).join('/').replace(/^%2F/, '/');

const PHONE = '(425) 600-7897';
const SITE = 'mikeysdetailing.com';
const YEAR = 2026;

const W = 5, H = 7, BLEED = 0.125, SAFE = 0.25;
const PW = W + 2 * BLEED, PH = H + 2 * BLEED;
const DPI = 300;
const RED = '#E31924', INK = '#141418', CREAM = '#FBF8F1', BLACK = '#0B0C0E', GREEN = '#1F6B45', GOLD = '#F2C14E';
const MIN_PT = 7;

const FS = path.join(__dirname, 'node_modules', '@fontsource');
const fontFace = (name, pkg, weight) =>
  `@font-face{font-family:'${name}';src:url(${fileUrl(path.join(FS, pkg, 'files', `${pkg}-latin-${weight}-normal.woff2`))}) format('woff2');font-weight:${weight}}`;

const fontFaceI = (name, pkg, weight) =>
  `@font-face{font-family:'${name}';font-style:italic;src:url(${fileUrl(path.join(FS, pkg, 'files', `${pkg}-latin-${weight}-italic.woff2`))}) format('woff2');font-weight:${weight}}`;

const CSS = `
${fontFace('Barlow Condensed', 'barlow-condensed', 600)}
${fontFace('Barlow Condensed', 'barlow-condensed', 800)}
${fontFace('Racing Sans One', 'racing-sans-one', 400)}
${fontFace('Inter', 'inter', 400)}
${fontFace('Inter', 'inter', 600)}
${fontFace('Inter', 'inter', 800)}
${fontFace('Caveat', 'caveat', 700)}
${fontFace('Cormorant Garamond', 'cormorant-garamond', 600)}
${fontFaceI('Cormorant Garamond', 'cormorant-garamond', 600)}
@page{margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
.page{position:relative;width:${PW}in;height:${PH}in;overflow:hidden}
.front{background:#140c08;color:#fff}
.back{background:${CREAM};color:${INK}}
.safe{position:absolute;left:${BLEED + SAFE}in;right:${BLEED + SAFE}in;top:${BLEED + SAFE}in;bottom:${BLEED + SAFE}in;display:flex;flex-direction:column;align-items:center}
.layer{position:absolute;inset:0}

/* front */
.front .bg{position:absolute;inset:-.4in;background:url('${fileUrl(NATIVITY)}') center/cover;filter:blur(.16in) brightness(.42) saturate(1.15)}
.front .shade{position:absolute;inset:0;background:radial-gradient(4.2in 5.2in at 50% 38%,rgba(0,0,0,0) 0%,rgba(0,0,0,.55) 100%),linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(10,5,2,.75) 100%)}
.front .art{position:relative;width:${ART_W}in;margin-top:.02in;padding:.045in;background:linear-gradient(135deg,#f6e3a1,#b8892e 40%,#f3d98a 65%,#9c7020);box-shadow:0 0 .22in rgba(255,200,110,.28),0 .05in .18in rgba(0,0,0,.6)}
.front .art .win{aspect-ratio:${ART_ASPECT};overflow:hidden;outline:.025in solid #1a0f08}
.front .art img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 56%}
.front .merry{font:italic 600 .56in/1 'Cormorant Garamond';color:#f7e3a6;margin-top:.14in;text-align:center;text-shadow:0 .02in .08in rgba(0,0,0,.6)}
.front .orn{display:flex;align-items:center;gap:.09in;margin-top:.06in;color:#e2c071;font:400 9pt/1 'Inter'}
.front .orn i{display:block;width:.85in;height:1px}
.front .orn i:first-child{background:linear-gradient(90deg,rgba(226,192,113,0),#e2c071)}
.front .orn i:last-child{background:linear-gradient(90deg,#e2c071,rgba(226,192,113,0))}
.front .sig{display:flex;align-items:center;gap:.14in;margin-top:.12in}
.front .sig img{height:.8in;display:block;filter:drop-shadow(0 .02in .04in rgba(0,0,0,.6))}
.front .from{font:600 9pt/1.3 'Inter';letter-spacing:.16em;text-transform:uppercase;color:#f4ede0}
.front .from b{display:block;font:800 11.5pt/1.1 'Inter';letter-spacing:.12em;color:#fff}

/* front, line drawing */
.front.line{background:radial-gradient(4.4in 4.4in at 50% 36%,#1a2740 0%,#0e1626 60%,#0a101c 100%)}
.front.line .rim{position:absolute;left:${BLEED + 0.14}in;right:${BLEED + 0.14}in;top:${BLEED + 0.14}in;bottom:${BLEED + 0.14}in;border:1.5px solid rgba(232,198,106,.7);border-radius:.14in}
.front.line .rim:after{content:"";position:absolute;inset:.06in;border:1px solid rgba(232,198,106,.25);border-radius:.1in}
.front.line .safe{justify-content:center}
.front.line .draw{width:4.4in;height:4.4in;margin-top:-.1in;color:#e8c66a}
.front.line .draw svg{width:100%;height:100%;display:block}
.front.line .merry{margin-top:.02in;text-shadow:none}
.front.line .sig img{filter:none}
.front.line .big{width:3.6in;display:block;margin-bottom:.15in}
.front.line .from.solo{text-align:center;margin-top:.22in}
.front.logo.top .merry{margin-top:.1in}
.front.logo.top .orn{margin-bottom:.2in}
.front.logo.top .big{margin-bottom:0}
.front.t-green{background:radial-gradient(4.4in 4.4in at 50% 36%,#1d5a3e 0%,#123d2a 60%,#0b2a1c 100%)}
.front.t-red{background:radial-gradient(4.4in 4.4in at 50% 36%,#7c1a1f 0%,#5a0e13 60%,#3d080c 100%)}
.front.t-snow{background:radial-gradient(4.4in 4.4in at 50% 40%,#22252c 0%,#121317 60%,#08090b 100%)}
.front.t-snow .rim{border-color:rgba(255,255,255,.45)}
.front.t-snow .rim:after{border-color:rgba(255,255,255,.15)}
.front .snow{position:absolute;inset:0}
.front .snow i{position:absolute;border-radius:50%;background:#fff}
.front.t-cream{background:${CREAM}}
.front.t-cream .rim{border-color:#b8973a}
.front.t-cream .rim:after{border-color:rgba(184,151,58,.35)}
.front.t-cream .merry{color:${RED}}
.front.t-cream .orn{color:#b8973a}
.front.t-cream .orn i:first-child{background:linear-gradient(90deg,rgba(184,151,58,0),#b8973a)}
.front.t-cream .orn i:last-child{background:linear-gradient(90deg,#b8973a,rgba(184,151,58,0))}
.front.t-cream .from{color:#3d3f47}
.front.t-cream .from b{color:${INK}}
.front.xb .full{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.front.xb .fade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(8,5,3,.85) 78%,rgba(8,5,3,.95) 100%)}
.front.xb .spacer{flex:1}
.front.xc .art{width:2.75in;padding:.035in}
.front.xc .art .win{aspect-ratio:3/3.1}
.front.xc .merry{font-size:.5in;margin-top:.14in}
.front.xc .big{width:1.75in;margin:.1in 0 0}
.front.xc .from.solo{margin-top:.08in}
.front.xt .safe{justify-content:center}
.front.xt .star{font:400 1.5in/1 'Inter';color:#e8c66a;text-shadow:0 0 .35in rgba(232,198,106,.55)}
.front.xt .merry{font-size:.95in;line-height:.95;margin-top:.15in}
.front.xt .orn{margin-top:.18in}
.front.xt .glory{font:italic 600 13pt/1 'Cormorant Garamond';color:#d9c58e;letter-spacing:.04em;margin-top:.14in}
.front.xt .sig{margin-top:.5in}
.front.arch .art{border-radius:2in 2in .06in .06in}
.front.arch .art .win{border-radius:1.96in 1.96in .03in .03in}
.front.t-cream .star{color:#b8973a;text-shadow:none}
.front.t-cream .glory{color:#8a7440}
.front.pcream{background:${CREAM}}
.front.pcream .bg,.front.pcream .shade{display:none}
.front.pcream .art{box-shadow:0 .04in .14in rgba(0,0,0,.25)}
.front.pcream .merry{color:${RED};text-shadow:none}
.front.pcream .orn{color:#b8973a}
.front.pcream .from{color:#3d3f47}
.front.pcream .from b{color:${INK}}
.front.pcream .sig img{filter:none}
.front .prim{position:absolute;left:${BLEED + 0.14}in;right:${BLEED + 0.14}in;top:${BLEED + 0.14}in;bottom:${BLEED + 0.14}in;border:1.5px solid rgba(232,198,106,.7);border-radius:.14in}
.front .prim:after{content:"";position:absolute;inset:.06in;border:1px solid rgba(232,198,106,.25);border-radius:.1in}
.front.pb-stars,.front.pb-navy{background:radial-gradient(4.6in 5in at 50% 38%,#1c2a46 0%,#0e1626 60%,#080d18 100%)}
.front.pb-green{background:radial-gradient(4.6in 5in at 50% 38%,#1d5a3e 0%,#123d2a 60%,#0b2a1c 100%)}
.front.pb-damask{background-color:#4a0c12;background-image:radial-gradient(4.6in 5in at 50% 38%,rgba(120,20,30,.6),rgba(0,0,0,.35)),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60'%3E%3Cg fill='none' stroke='%23e8c66a' stroke-opacity='.22' stroke-width='1.2'%3E%3Cpath d='M30 8 C36 18 36 24 30 30 C24 24 24 18 30 8Z M30 52 C24 42 24 36 30 30 C36 36 36 42 30 52Z M8 30 C18 24 24 24 30 30 C24 36 18 36 8 30Z M52 30 C42 36 36 36 30 30 C36 24 42 24 52 30Z'/%3E%3Ccircle cx='0' cy='0' r='4'/%3E%3Ccircle cx='60' cy='0' r='4'/%3E%3Ccircle cx='0' cy='60' r='4'/%3E%3Ccircle cx='60' cy='60' r='4'/%3E%3C/g%3E%3C/svg%3E");background-size:100% 100%,.42in .42in}
.front .stars{position:absolute;inset:0}
.front .stars i{position:absolute;border-radius:50%;background:#fff}
.front .stars b{position:absolute;font:400 .13in/1 'Inter';color:#f3dc9a;opacity:.85}
.front .hsig{display:flex;flex-direction:column;align-items:center;margin-top:.06in}
.front .hsig img{width:2.4in;display:block;margin-top:.04in}
.front .hsig .from{font:600 8pt/1 'Inter';letter-spacing:.22em}
.front.solo .safe{justify-content:center}
.front.solo .art{width:2.05in}
.front.solo .merry{font-size:.46in;margin-top:.12in}
.front.solo .smsg{font:400 9.6pt/1.5 'Inter';color:#e9e4d8;text-align:center;margin-top:.12in;padding:0 .12in;text-wrap:pretty}
.front.solo .sbless{font:italic 600 13pt/1 'Cormorant Garamond';color:#f7e3a6;margin-top:.12in}
.front.solo .slogo{width:2.1in;display:block;margin-top:.16in}
.front.solo.pcream .smsg{color:#2a2c33}
.front.solo.pcream .sbless{color:#8a7440}
.front.solo.pcream .prim{border-color:#b8973a}
.front.solo.pcream .prim:after{border-color:rgba(184,151,58,.35)}
.front.cream{background:${CREAM};color:${INK}}
.front.cream .rim{border-color:#b8973a}
.front.cream .rim:after{border-color:rgba(184,151,58,.35)}
.front.cream .draw{color:${RED}}
.front.cream .merry{color:${INK}}
.front.cream .orn{color:#b8973a}
.front.cream .orn i:first-child{background:linear-gradient(90deg,rgba(184,151,58,0),#b8973a)}
.front.cream .orn i:last-child{background:linear-gradient(90deg,#b8973a,rgba(184,151,58,0))}
.front.cream .from{color:#3d3f47}
.front.cream .from b{color:${INK}}

/* back */
.back .border{position:absolute;left:${BLEED + 0.14}in;right:${BLEED + 0.14}in;top:${BLEED + 0.14}in;bottom:${BLEED + 0.14}in;border:1.5px solid #b8973a;border-radius:.14in}
.back .border:after{content:"";position:absolute;inset:.06in;border:1px solid rgba(184,151,58,.35);border-radius:.1in}
.back .cross{font:400 11pt/1 'Inter';color:#b8973a;margin-top:.18in}
.back .eng{font:400 9pt/1.45 'Inter';font-style:italic;color:#7a7c84;text-align:center;margin-top:.06in;padding:0 .2in}
.back .msg{margin-top:.3in;padding:0 .16in;font:400 11.3pt/1.52 'Inter';color:#2a2c33;align-self:stretch}
.back .msg p:first-child{font-weight:600;color:${INK}}
.back .msg p{text-wrap:pretty}
.back .msg p+p{margin-top:.1in}
.back .lines{align-self:stretch;margin:.45in .16in 0;display:flex;flex-direction:column;gap:.34in}
.back .lines i{display:block;border-bottom:1.2px solid #b9b4a8;height:0}
.back .bless{align-self:flex-start;margin:.3in 0 0 .16in;font:400 11pt/1 'Inter';color:#2a2c33}
.back .sig{align-self:flex-start;margin:.05in 0 0 .16in;width:2in;height:.42in;border-bottom:1.2px solid #b9b4a8}
.back .foot{margin-top:auto;align-self:stretch;display:flex;align-items:center;justify-content:space-between;padding:0 .12in;gap:.15in}
.back .foot img{width:1.9in;display:block}
.back .foot .c{text-align:right;font:600 9pt/1.4 'Inter';color:#3d3f47}
.back .credit{align-self:stretch;text-align:center;font:400 7pt/1 'Inter';color:#9a9ca3;margin-top:.08in}
.back .foot .c b{font-weight:800;color:${INK}}

.sheet{position:relative;width:11in;height:8.5in;background:#fff;overflow:hidden}
.fold .half{position:absolute;overflow:hidden}
.crop{position:absolute;background:#000}
`;

// The nativity scene: Mikey's image (2026-12-07; he has permission to use
// it). It arrived at 456 x 800 px; the asset is a 4x Real-ESRGAN upscale
// (see the README). Swap in the original full-size file if he finds it.
const sig = () => `<div class="sig">
      <img src="${fileUrl(TRUCK)}">
      <div class="from">from<b>Mikey's Mobile Detailing</b></div>
    </div>`;
// One side only (Mikey, 2026-12-07: in case he can only print one side): the
// picture, the greeting and the message on the front, the back left blank
// for his handwritten note.
const SOLO_MSG = `Thank you for supporting my business this year in any way you did, big or small. I'm wishing you and your family a blessed Christmas and a happy new year, and I hope to see you soon.`;
const extraFronts = {
  solo: () => `<div class="page front arch solo${LOGO_THEME === 'cream' ? ' pcream' : ' pb-stars'}" id="front">
  ${LOGO_THEME === 'cream' ? '' : stars(0.54, 0.93)}<div class="prim"></div>
  <div class="safe">
    <div class="art"><div class="win"><img src="${fileUrl(NATIVITY)}"></div></div>
    <div class="merry">Merry Christmas</div>
    <div class="orn"><i></i>&#10022;<i></i></div>
    <div class="smsg">${SOLO_MSG}</div>
    <div class="sbless">God bless,</div>
    <img class="slogo" src="${fileUrl(LOGO_THEME === 'cream' ? path.join(BRAND, 'transparent-png', 'horizontal-light.png') : HLOGO)}">
  </div>
</div>`,
  // the picture edge to edge, words over a dark fade at the bottom
  bleed: () => `<div class="page front xb" id="front">
  <img class="full" src="${fileUrl(NATIVITY)}"><div class="fade"></div>
  <div class="safe"><div class="spacer"></div>
    <div class="merry">Merry Christmas</div>
    <div class="orn"><i></i>&#10022;<i></i></div>
    ${sig()}
  </div>
</div>`,
  // the picture on top, the truck big underneath
  combo: () => `<div class="page front line xc t-${process.env.LOGO_THEME || 'snow'}${ARCH ? ' arch' : ''}" id="front">
  <div class="rim"></div>
  <div class="safe">
    <div class="art"><div class="win"><img src="${fileUrl(NATIVITY)}"></div></div>
    <div class="merry">Merry Christmas</div>
    <img class="big" src="${fileUrl(TRUCK)}">
    <div class="from solo">from<b>Mikey's Mobile Detailing</b></div>
  </div>
</div>`,
  // no picture: the star and the words
  type: () => `<div class="page front line xt t-${LOGO_THEME}" id="front">
  <div class="rim"></div>
  <div class="safe">
    <div class="star">&#10022;</div>
    <div class="merry">Merry<br>Christmas</div>
    <div class="orn"><i></i>&#10022;<i></i></div>
    <div class="glory">Glory to God in the highest</div>
    ${sig()}
  </div>
</div>`,
};
const front = () => extraFronts[FRONT_STYLE] ? extraFronts[FRONT_STYLE]() : FRONT_STYLE === 'logo' ? `<div class="page front line logo t-${LOGO_THEME}${LOGO_TOP ? ' top' : ''}" id="front">
  ${LOGO_THEME === 'snow' ? snow() : ''}<div class="rim"></div>
  <div class="safe">
    ${LOGO_TOP ? `<div class="merry">Merry Christmas</div><div class="orn"><i></i>&#10022;<i></i></div>` : ''}
    <img class="big" src="${fileUrl(TRUCK)}">
    ${LOGO_TOP ? '' : `<div class="merry">Merry Christmas</div><div class="orn"><i></i>&#10022;<i></i></div>`}
    <div class="from solo">from<b>Mikey's Mobile Detailing</b></div>
  </div>
</div>` : FRONT_STYLE.startsWith('line') || FRONT_STYLE === 'silhouette' ? `<div class="page front line${FRONT_STYLE === 'line-cream' ? ' cream' : ''}" id="front">
  <div class="rim"></div>
  <div class="safe">
    <div class="draw">${LINE_ART}</div>
    <div class="merry">Merry Christmas</div>
    <div class="orn"><i></i>&#10022;<i></i></div>
    ${sig()}
  </div>
</div>` : `<div class="page front${ARCH ? ' arch' : ''}${LOGO_THEME === 'cream' ? ' pcream' : ''} pb-${PIC_BG}" id="front">
  ${PIC_BG === 'blur' ? '<div class="bg"></div><div class="shade"></div>' : ''}${PIC_BG === 'stars' ? stars() : ''}${PIC_BG !== 'blur' ? '<div class="prim"></div>' : ''}
  <div class="safe">
    <div class="art"><div class="win"><img src="${fileUrl(NATIVITY)}"></div></div>
    <div class="merry">Merry Christmas</div>
    <div class="orn"><i></i>&#10022;<i></i></div>
    ${SIG === 'logo' ? `<div class="hsig"><div class="from">from</div><img src="${fileUrl(HLOGO)}"></div>` : `<div class="sig">
      <img src="${fileUrl(TRUCK)}">
      <div class="from">from<b>Mikey's Mobile Detailing</b></div>
    </div>`}
  </div>
</div>`;

const back = (id) => `<div class="page back" id="${id}">
  <div class="border"></div>
  <div class="safe">
    <div class="cross">&#10013;</div>
    <div class="eng">Glory to God in the highest, and on earth peace to men of good will.<br>Luke 2:14</div>
    <div class="msg">
      <p>Merry Christmas to you and your family!</p>
      <p>Thank you for supporting my business this year in any way you did, big or small. I'm wishing you and your family a blessed Christmas and a happy new year, and I hope to see you soon.</p>
    </div>
    <div class="lines"><i></i><i></i><i></i><i></i></div>
    <div class="bless">God bless,</div>
    <div class="sig"></div>
    <div class="foot">
      <img src="${fileUrl(path.join(BRAND, 'transparent-png', 'horizontal-light.png'))}">
      <div class="c"><b>${PHONE}</b><br>${SITE}</div>
    </div>
  </div>
</div>`;

// Front on the right half, back on the left, meeting at the fold (same as
// the gift card's letter sheet): print one side, cut, fold, print outside.
const foldSheet = () => {
  const left = (11 - 2 * W) / 2, top = (8.5 - H) / 2, mid = left + W;
  const L = 0.22, off = 0.16, T = 0.01;
  let marks = '';
  for (const x of [left, left + 2 * W]) {
    marks += `<div class="crop" style="left:${x - T / 2}in;top:${top - off - L}in;width:${T}in;height:${L}in"></div>`;
    marks += `<div class="crop" style="left:${x - T / 2}in;top:${top + H + off}in;width:${T}in;height:${L}in"></div>`;
  }
  for (const y of [top, top + H]) {
    marks += `<div class="crop" style="left:${left - off - L}in;top:${y - T / 2}in;width:${L}in;height:${T}in"></div>`;
    marks += `<div class="crop" style="left:${left + 2 * W + off}in;top:${y - T / 2}in;width:${L}in;height:${T}in"></div>`;
  }
  for (const y of [top - off - L, top + H + off])
    marks += `<div style="position:absolute;left:${mid - T / 2}in;top:${y}in;width:0;height:${L}in;border-left:1px dashed #000"></div>`;
  const backHalf = `<div class="half" style="left:${left - BLEED}in;top:${top - BLEED}in;width:${W + BLEED}in;height:${PH}in"><div style="position:absolute;left:0;top:0">${back('fb')}</div></div>`;
  const frontHalf = `<div class="half" style="left:${mid}in;top:${top - BLEED}in;width:${W + BLEED}in;height:${PH}in"><div style="position:absolute;left:-${BLEED}in;top:0">${front().replace('id="front"', 'id="ff"')}</div></div>`;
  const note = `<div style="position:absolute;left:0;right:0;bottom:.12in;text-align:center;font:400 7.5pt/1 'Inter';color:#888">Print at Actual size / 100%, one side, on cardstock. Cut on the solid marks, fold on the dashed ones, print outside.</div>`;
  return `<div class="sheet fold" id="sheet">${backHalf}${frontHalf}${marks}${note}</div>`;
};

(async () => {
  fs.mkdirSync(path.join(OUT, 'print-files', '5x7'), { recursive: true });
  fs.mkdirSync(path.join(OUT, 'print-files', 'letter'), { recursive: true });
  const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  const ctx = await browser.newContext({ deviceScaleFactor: DPI / 96, viewport: { width: Math.ceil(PW * 96), height: Math.ceil(PH * 96) } });
  const page = await ctx.newPage();
  const problems = [];
  const render = async (body, name) => {
    const tmp = path.join(OUT, `.render-${name}.html`);
    fs.writeFileSync(tmp, `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${body}</body></html>`);
    await page.goto(fileUrl(tmp));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForFunction(() => [...document.images].every((i) => i.complete && i.naturalWidth > 0));
    fs.unlinkSync(tmp);
  };
  const checkCopy = async (label) => {
    const text = (await page.evaluate(() => document.body.innerText)).replace(/ /g, ' ');
    const banned = [[/—|&mdash;/, 'an em dash'], [/insur|licens/i, 'licensed/insured'], [/\$\d/, 'a price'],
      [/\bwe\b|\bour\b/i, 'business "we"'], [/\boffer\b|\bfree\b|% off|discount/i, 'an offer'], [/\b\d{2,3} reviews\b/i, 'a review count'],
      [/lynnwood|edmonds/i, 'a town he does not serve']];
    for (const [re, what] of banned) if (re.test(text)) problems.push(`${label}: copy contains ${what}: "${text.match(re)[0]}"`);
    const small = await page.evaluate((min) => [...document.querySelectorAll('body *')].filter((n) => [...n.childNodes].some((c) => c.nodeType === 3 && c.textContent.trim()))
      .map((n) => [n.className || n.tagName, parseFloat(getComputedStyle(n).fontSize) * 0.75]).filter(([, pt]) => pt < min - 0.05), MIN_PT);
    for (const [cls, pt] of small) if (!/sheet|fold/.test(cls) && cls !== 'DIV') problems.push(`${label}: ${cls} is ${pt.toFixed(1)} pt, under ${MIN_PT} pt`);
  };
  const checkSafe = async (id, label) => {
    const over = await page.evaluate(({ id, BLEED, SAFE }) => {
      const pg = document.getElementById(id).getBoundingClientRect(), dpi = pg.width / (BLEED * 2 + 5);
      const lo = (BLEED + SAFE) * dpi, out = [];
      for (const n of document.getElementById(id).querySelectorAll('.safe > *')) {
        const r = n.getBoundingClientRect(); if (!r.width || !r.height) continue;
        const x0 = r.left - pg.left, y0 = r.top - pg.top, x1 = r.right - pg.left, y1 = r.bottom - pg.top;
        if (x0 < lo - 0.5 || y0 < lo - 0.5 || x1 > pg.width - lo + 0.5 || y1 > pg.height - lo + 0.5) out.push(n.className || n.tagName);
      }
      return out;
    }, { id, BLEED, SAFE });
    if (over.length) problems.push(`${label}: outside the safe area: ${[...new Set(over)].join(', ')}`);
    const spill = await page.evaluate((id) => { const s = document.querySelector('#' + id + ' .safe'); return s.scrollHeight - s.clientHeight; }, id);
    if (spill > 1) problems.push(`${label}: copy spills ${spill}px past the safe area`);
  };

  if (FRONT_ONLY) {
    await render(front(), 'front');
    const b0 = Math.round(BLEED * DPI);
    await sharp(await (await page.$('#front')).screenshot({ type: 'png' })).extract({ left: b0, top: b0, width: W * DPI, height: H * DPI }).resize({ width: 900 }).toFile(FRONT_ONLY);
    await browser.close();
    console.log('wrote ' + FRONT_ONLY);
    return;
  }
  await render(front(), 'front');
  await checkCopy('front'); await checkSafe('front', 'front');
  const frontPng = await (await page.$('#front')).screenshot({ type: 'png' });
  await page.pdf({ path: path.join(OUT, 'print-files', '5x7', 'front.pdf'), width: `${PW}in`, height: `${PH}in`, printBackground: true });

  await render(back('back'), 'back');
  await checkCopy('back'); await checkSafe('back', 'back');
  const backPng = await (await page.$('#back')).screenshot({ type: 'png' });
  await page.pdf({ path: path.join(OUT, 'print-files', '5x7', 'back.pdf'), width: `${PW}in`, height: `${PH}in`, printBackground: true });

  await page.setViewportSize({ width: Math.ceil(11 * 96), height: Math.ceil(8.5 * 96) });
  await render(foldSheet(), 'fold');
  const foldPng = await (await page.$('#sheet')).screenshot({ type: 'png' });
  await page.pdf({ path: path.join(OUT, 'print-files', 'letter', 'fold.pdf'), width: '11in', height: '8.5in', printBackground: true });

  const b = Math.round(BLEED * DPI);
  const trim = (buf) => sharp(buf).extract({ left: b, top: b, width: W * DPI, height: H * DPI });
  await trim(frontPng).resize({ width: 900 }).toFile(path.join(OUT, 'preview-front.png'));
  await trim(backPng).resize({ width: 900 }).toFile(path.join(OUT, 'preview-back.png'));
  await sharp(foldPng).resize({ width: 1650 }).toFile(path.join(OUT, 'preview-fold.png'));
  const fr = await trim(frontPng).resize({ width: 520 }).png().toBuffer();
  const bk = await trim(backPng).resize({ width: 520 }).png().toBuffer();
  await sharp({ create: { width: 1300, height: 900, channels: 3, background: '#2b2d33' } })
    .composite([{ input: fr, left: 80, top: 80 }, { input: bk, left: 700, top: 80 }])
    .png().toFile(path.join(OUT, 'mockup.png'));
  await browser.close();

  if (problems.length) { problems.forEach((p) => console.error('  FAIL', p)); process.exit(1); }
  console.log('  copy, type sizes and safe area ok');
  console.log('wrote print/christmas-card/print-files/5x7/front.pdf, back.pdf, letter/fold.pdf and the previews');
})().catch((e) => { console.error(e); process.exit(1); });
