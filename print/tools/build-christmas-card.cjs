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
//   - room on the back for a line in his own handwriting, which is the part
//     a customer actually keeps the card for

const { chromium } = require('playwright');
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..', '..');
const OUT = path.join(__dirname, '..', 'christmas-card');
const BRAND = path.join(ROOT, 'social', 'brand', 'logo-final');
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

// Seeded so every run draws the same snow.
let seed = 7;
const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);

const CSS = `
${fontFace('Barlow Condensed', 'barlow-condensed', 600)}
${fontFace('Barlow Condensed', 'barlow-condensed', 800)}
${fontFace('Racing Sans One', 'racing-sans-one', 400)}
${fontFace('Inter', 'inter', 400)}
${fontFace('Inter', 'inter', 600)}
${fontFace('Inter', 'inter', 800)}
${fontFace('Caveat', 'caveat', 700)}
@page{margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
.page{position:relative;width:${PW}in;height:${PH}in;overflow:hidden}
.front{background:radial-gradient(4in 3.4in at 50% 44%,#1c1416 0%,${BLACK} 70%);color:#fff}
.back{background:${CREAM};color:${INK}}
.safe{position:absolute;left:${BLEED + SAFE}in;right:${BLEED + SAFE}in;top:${BLEED + SAFE}in;bottom:${BLEED + SAFE}in;display:flex;flex-direction:column;align-items:center}
.layer{position:absolute;inset:0}

/* front */
.front .truck{position:relative;width:3.9in;margin-top:1.02in}
.front .truck img{display:block;width:100%}
.front .truck svg.tree{position:absolute;left:19%;width:62%;top:-11%}
.front .merry{font:400 .66in/1 'Racing Sans One';color:${RED};-webkit-text-stroke:.022in #fff;paint-order:stroke fill;letter-spacing:.01em;margin-top:.22in;text-align:center}
.front .merry span{display:block}
.front .from{font:700 .3in/1 'Caveat';color:#f4f1ea;margin-top:.16in}
.front .rule{display:flex;align-items:center;gap:.1in;margin-top:.14in;font:800 9.5pt/1 'Barlow Condensed';letter-spacing:.24em;color:rgba(255,255,255,.75)}
.front .rule i{display:block;width:.5in;height:2px;background:${RED}}

/* back */
.back .border{position:absolute;left:${BLEED + 0.14}in;right:${BLEED + 0.14}in;top:${BLEED + 0.14}in;bottom:${BLEED + 0.14}in;border:1.5px solid ${GREEN};border-radius:.14in}
.back .border:after{content:"";position:absolute;inset:.06in;border:1px dashed rgba(227,25,36,.4);border-radius:.1in}
.back .head{font:400 .42in/1 'Racing Sans One';color:${RED};margin-top:.32in;text-align:center}
.back .sub{font:800 8.5pt/1 'Inter';letter-spacing:.3em;text-transform:uppercase;color:${GREEN};margin-top:.1in;padding-left:.3em}
.back .msg{margin-top:.3in;padding:0 .16in;font:400 11.6pt/1.6 'Inter';color:#2a2c33;align-self:stretch}
.back .msg p+p{margin-top:.12in}
.back .lines{align-self:stretch;margin:.22in .16in 0;display:flex;flex-direction:column;gap:.34in}
.back .lines i{display:block;border-bottom:1.2px solid #b9b4a8;height:0}
.back .sig{align-self:flex-end;margin:.26in .2in 0 0;font:700 .44in/1 'Caveat';color:#1b2a6b}
.back .foot{margin-top:auto;align-self:stretch;display:flex;align-items:center;justify-content:space-between;padding:0 .12in;gap:.15in}
.back .foot img{width:1.9in;display:block}
.back .foot .c{text-align:right;font:600 9pt/1.4 'Inter';color:#3d3f47}
.back .foot .c b{font-weight:800;color:${INK}}

.sheet{position:relative;width:11in;height:8.5in;background:#fff;overflow:hidden}
.fold .half{position:absolute;overflow:hidden}
.crop{position:absolute;background:#000}
`;

// A tree tied to the roof, trunk to the right, the way you bring one home.
const treeSvg = () => {
  const g = '#1E6B3F', g2 = '#155230', g3 = '#2E8A52';
  let boughs = '';
  // Layered boughs from the tip (left) to the base (right).
  for (let i = 0; i < 7; i++) {
    const x = 18 + i * 30, h = 14 + i * 7.5;
    boughs += `<path d="M${x} 50 L${x + 46} ${50 - h} L${x + 40} 50 L${x + 46} ${50 + h} Z" fill="${i % 2 ? g : g2}"/>`;
    boughs += `<path d="M${x + 6} 50 L${x + 46} ${50 - h * 0.62} L${x + 38} 50 Z" fill="${g3}" opacity=".7"/>`;
  }
  const trunk = `<rect x="246" y="42" width="40" height="16" rx="3" fill="#6B4423"/><ellipse cx="286" cy="50" rx="4" ry="8" fill="#A0703F"/>`;
  // Snow on the top edge of the boughs.
  let snow = '';
  for (let i = 0; i < 7; i++) { const x = 18 + i * 30, h = 14 + i * 7.5; snow += `<path d="M${x + 30} ${50 - h * 0.66} Q${x + 40} ${48 - h} ${x + 47} ${50 - h} L${x + 44} ${53 - h} Q${x + 38} ${52 - h * 0.85} ${x + 32} ${53 - h * 0.62} Z" fill="#fff" opacity=".92"/>`; }
  const ropes = [90, 175].map((x) => `<rect x="${x}" y="${x < 120 ? 26 : 16}" width="5" height="${x < 120 ? 50 : 68}" fill="${RED}" stroke="#fff" stroke-width="1.2"/>`).join('');
  return `<svg class="tree" viewBox="0 0 300 100" xmlns="http://www.w3.org/2000/svg">${trunk}${boughs}${snow}${ropes}</svg>`;
};

// String lights across the top and falling snow, both edge to edge (bleed).
const decor = () => {
  const wpx = PW * 100, hpx = PH * 100; // 1 unit = 0.01 in
  const sag = (x) => 18 + 34 * Math.sin(Math.PI * ((x % (wpx / 2)) / (wpx / 2)));
  let wire = 'M0 18';
  for (let x = 0; x <= wpx; x += 5) wire += ` L${x} ${sag(x).toFixed(1)}`;
  const cols = [RED, GOLD, '#3FB36B', '#5AA9E6', '#FFFFFF'];
  let bulbs = '';
  let n = 0;
  for (let x = 22; x < wpx - 10; x += 43) {
    const y = sag(x), c = cols[n++ % cols.length];
    bulbs += `<circle cx="${x}" cy="${y + 14}" r="17" fill="${c}" opacity=".18"/>`;
    bulbs += `<rect x="${x - 4}" y="${y}" width="8" height="7" rx="1.5" fill="#4a4c52"/>`;
    bulbs += `<ellipse cx="${x}" cy="${y + 15}" rx="6.5" ry="10" fill="${c}"/><ellipse cx="${x - 2}" cy="${y + 11}" rx="2" ry="3.5" fill="#fff" opacity=".55"/>`;
  }
  let flakes = '';
  for (let i = 0; i < 140; i++) {
    const x = rnd() * wpx, y = 70 + rnd() * (hpx - 70), r = 1.2 + rnd() * 3.2;
    flakes += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#fff" opacity="${(0.25 + rnd() * 0.5).toFixed(2)}"/>`;
  }
  // A drift along the bottom.
  let drift = `M0 ${hpx} L0 ${hpx - 46}`;
  for (let x = 0; x <= wpx; x += 10) drift += ` L${x} ${(hpx - 46 - 14 * Math.sin(x / 47) - 8 * Math.sin(x / 19)).toFixed(1)}`;
  drift += ` L${wpx} ${hpx} Z`;
  return `<svg class="layer" viewBox="0 0 ${wpx} ${hpx}" preserveAspectRatio="none">${flakes}<path d="${drift}" fill="#F4F6F8"/><path d="${wire}" fill="none" stroke="#2b2d31" stroke-width="2.4"/>${bulbs}</svg>`;
};

const front = () => `<div class="page front" id="front">
  ${decor()}
  <div class="safe">
    <div class="truck"><img src="${fileUrl(path.join(BRAND, 'transparent-png', 'icon.png'))}">${treeSvg()}</div>
    <div class="merry"><span>Merry</span><span>Christmas</span></div>
    <div class="from">from Mikey's Mobile Detailing</div>
  </div>
</div>`;

const back = (id) => `<div class="page back" id="${id}">
  <div class="border"></div>
  <div class="safe">
    <div class="head">Thank you!</div>
    <div class="sub">Merry Christmas · ${YEAR}</div>
    <div class="msg">
      <p>Thank you for letting me take care of your car this year. It's just me doing this, so every booking, every repeat visit and every time you passed my name along really does keep it going.</p>
      <p>Merry Christmas to you and your family. I'll see you in the new year.</p>
    </div>
    <div class="lines"><i></i><i></i><i></i><i></i></div>
    <div class="sig">Mikey</div>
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
