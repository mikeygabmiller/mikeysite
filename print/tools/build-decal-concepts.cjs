// Three "more professional" directions for the car window decals (Mikey,
// 2026-12-15: "i want to equip my car with more professional window decals").
// Mockups only, on a dark back-window panel at true proportions. Writes
// print/car-decal/concepts/concepts.png. Nothing here is a print file yet:
// the one Mikey picks gets its own generator like build-car-decal.cjs.
//
//   cd print/tools && node build-decal-concepts.cjs
//
// Same rules as the current decal (print/car-decal/README.md): the phone and
// website are facts-table copies, no prices, no offer, no review count, no em
// dashes, never on the front door glass.

const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..', '..');
const OUT = path.join(ROOT, 'print', 'car-decal', 'concepts');
const FS = path.join(__dirname, 'node_modules', '@fontsource');
const LOGO = path.join(ROOT, 'social', 'brand', 'logo-final', 'transparent-png', 'horizontal-dark.png');
const WM = fs.readFileSync(path.join(ROOT, 'social', 'brand', 'logo-final', 'svg', 'wordmark-dark.svg'), 'utf8');
const url = p => 'file://' + p;
const PHONE = '425-600-7897';
const SITE = 'mikeysdetailing.com';

// MIKEY'S from the vector wordmark: path 0 is MIKEY'S (red, white stroke), path 2 the sparkle.
const wmPaths = WM.match(/<path[^>]*\/>/g);
const wmG = WM.match(/<g transform="([^"]+)"/)[1];
const markSvg = (fill, stroke, sparkle) => {
  let p0 = wmPaths[0].replace(/fill="[^"]*"/, `fill="${fill}"`);
  p0 = stroke ? p0 : p0.replace(/stroke="[^"]*"/, 'stroke="none"');
  const p2 = sparkle ? wmPaths[2].replace(/fill="[^"]*"/, `fill="${sparkle}"`) : '';
  return `<svg viewBox="40 50 650 175" xmlns="http://www.w3.org/2000/svg"><g transform="${wmG}">${p0}${p2}</g></svg>`;
};

const font = (pkg, w) => path.join(FS, pkg, 'files', `${pkg}-latin-${w}-normal.woff2`);
const css = `
@font-face{font-family:Barlow;src:url(${url(font('barlow-condensed', 600))});font-weight:600}
@font-face{font-family:Barlow;src:url(${url(font('barlow-condensed', 700))});font-weight:700}
@font-face{font-family:Fira;src:url(${url(font('fira-sans-extra-condensed', 700))});font-weight:700}
*{box-sizing:border-box}
body{margin:0;background:#e9e7e2;font-family:Barlow;color:#111;width:1500px}
h1{font:700 40px Barlow;margin:36px 40px 4px}
.sub{font:600 22px Barlow;color:#555;margin:0 40px 24px}
.row{display:flex;gap:28px;align-items:flex-start;margin:0 40px 34px;background:#fff;border-radius:14px;padding:22px}
.lab{width:330px;flex:none}
.lab b{font:700 34px Barlow;display:block}
.lab p{font:600 19px/1.3 Barlow;color:#444;margin:8px 0}
.lab .cost{color:#b3121b}
/* 1 css px = 0.02 in, so 1 in = 50px: the decals are true to scale against each other. The glass is only a backdrop. */
.glass{position:relative;width:1050px;height:470px;border-radius:120px 120px 26px 26px/60px 60px 26px 26px;
  background:linear-gradient(160deg,#3a4049 0%,#1b1f25 45%,#0b0d10 100%);overflow:hidden;flex:none}
.glass:before{content:'';position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.08) 42%,transparent 55%)}
.dots{position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 22px #050506}
.def{position:absolute;left:60px;right:60px;height:1px;background:rgba(230,140,80,.22)}
.brake{position:absolute;left:50%;bottom:24px;width:240px;height:22px;margin-left:-120px;background:#2a0b0d;border-radius:6px}
.decal{position:absolute;right:70px;bottom:52px}
.note{position:absolute;left:34px;top:30px;font:600 16px Barlow;color:rgba(255,255,255,.55)}
.ruler{font:600 15px Barlow;color:#777;margin-top:6px}
/* A: sign-shop white */
.a{width:550px;text-align:center;color:#fff}
.a .mk svg{width:430px;display:block;margin:0 auto}
.a .md{white-space:nowrap;display:flex;align-items:center;gap:14px;margin:10px 0 6px;font:600 40px Barlow;letter-spacing:.32em}
.a .md i{flex:1;height:6px;background:#fff}
.a .ph{font:700 92px/1 Barlow;letter-spacing:.02em}
.a .st{font:600 34px Barlow;letter-spacing:.08em;margin-top:4px}
/* B: two-colour, red + white */
.b{width:550px;text-align:center;color:#fff}
.b .mk svg{width:430px;display:block;margin:0 auto}
.b .md{white-space:nowrap;display:flex;align-items:center;gap:14px;margin:10px 0 6px;font:600 40px Barlow;letter-spacing:.32em}
.b .md i{flex:1;height:6px;background:#E31924}
.b .ph{font:700 92px/1 Barlow;letter-spacing:.02em}
.b .st{font:600 34px Barlow;letter-spacing:.08em;margin-top:4px;color:#fff}
/* C: printed full colour, the real logo */
.c{width:600px;text-align:center;color:#fff}
.c img{width:600px;display:block}
.c .ph{font:700 78px/1 Barlow;letter-spacing:.02em;margin-top:2px}
.c .st{font:600 30px Barlow;letter-spacing:.08em;margin-top:2px}
.side{position:relative;width:660px;height:275px;margin-top:14px;border-radius:18px 90px 18px 18px;
  background:linear-gradient(160deg,#3a4049,#0b0d10);overflow:hidden}
.side .s{position:absolute;left:40px;right:40px;bottom:36px;text-align:center;color:#fff}
.side .s .mk svg{width:330px;display:block;margin:0 auto}
.side .s .l{font:700 70px/1 Barlow;letter-spacing:.02em}
`;

const glass = (inner, note) => `<div class="glass">${[90,140,190,240,290,340].map(y=>`<div class="def" style="top:${y}px"></div>`).join('')}
<div class="brake"></div><div class="dots"></div><div class="note">${note}</div><div class="decal">${inner}</div></div>`;

const A = `<div class="a"><div class="mk">${markSvg('#FFFFFF', false, '#FFFFFF')}</div>
<div class="md"><i></i>MOBILE DETAILING<i></i></div><div class="ph">${PHONE}</div><div class="st">${SITE}</div></div>`;
const B = `<div class="b"><div class="mk">${markSvg('#E31924', false, '#FFFFFF')}</div>
<div class="md"><i></i>MOBILE DETAILING<i></i></div><div class="ph">${PHONE}</div><div class="st">${SITE}</div></div>`;
const C = `<div class="c"><img src="${url(LOGO)}"><div class="ph">${PHONE}</div><div class="st">${SITE}</div></div>`;

const sideB = `<div class="side"><div class="s"><div class="mk">${markSvg('#E31924', false, '#FFFFFF')}</div><div class="l">${PHONE}</div></div></div>`;
const sideA = sideB.replace(markSvg('#E31924', false, '#FFFFFF'), markSvg('#FFFFFF', false, '#FFFFFF'));

const row = (t, lines, g, side) => `<div class="row"><div class="lab"><b>${t}</b>${lines.map(l=>`<p${l.startsWith('$')?' class="cost"':''}>${l}</p>`).join('')}</div>
<div>${g}<div class="ruler">Back window, lower corner, clear of the third brake light. Decal about 11 to 12 in wide</div>${side||''}</div></div>`;

const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
<h1>Window decals: three cleaner directions</h1>
<div class="sub">Same facts as now (name, what, number, site). What changes is the type and the hierarchy. Mockups, not print files.</div>
${row('A. Sign-shop white', ['One colour cut vinyl, all white.', 'The logo\'s own MIKEY\'S and spaced MOBILE DETAILING instead of the yard-sign type.', 'Lasts about 6 years (ORACAL 651).', '$ About the same as your first order'], glass(A, 'A'), sideA)}
${row('B. Red and white', ['Two colour cut vinyl: MIKEY\'S and the rules in brand red, the rest white.', 'Looks like the logo, still lasts like cut vinyl.', 'My pick.', '$ A bit more: two colours layered'], glass(B, 'B'), sideB)}
${row('C. Full logo, printed', ['The real logo with the truck and foam, printed and laminated, cut to shape.', 'Most "branded", but busy at 40 ft and the truck reads as a red blob from the street.', '$ Most: printed + laminated + contour cut'], glass(C, 'C'))}
</body></html>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch(fs.existsSync('/opt/pw-browsers/chromium') ? { executablePath: '/opt/pw-browsers/chromium' } : {});
  const p = await b.newPage({ viewport: { width: 1500, height: 800 }, deviceScaleFactor: 2 });
  const tmp = path.join(OUT, '.concepts.html'); fs.writeFileSync(tmp, html);
  await p.goto(url(tmp), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(OUT, 'concepts.png'), fullPage: true });
  await b.close(); fs.unlinkSync(tmp);
  console.log('wrote', path.join(OUT, 'concepts.png'));
})();
