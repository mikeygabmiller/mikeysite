// Drives the embedded quote calculator on a page that has the starter, with
// the calendar, the lead form and every tag faked: nothing leaves this machine.
//   NODE_PATH=$(npm root -g) node tools/qqc-embed-test.cjs [/everett/]
// Serves the repo itself under the live hostname, because the tracking only
// runs there. Checks: every price matches the homepage's, both ways of sending
// work and say which page they came from, tracking lands once, Back closes it,
// a door hanger visit keeps its free extras, and a failed load goes home.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..'), SITE = 'https://mikeysdetailing.com', PAGE = process.argv[2] || '/everett/';
const TYPES = { html: 'text/html', js: 'text/javascript', css: 'text/css', webp: 'image/webp', png: 'image/png', svg: 'image/svg+xml' };
const OTHER = 'main a[href$="#booking"]:not([data-qqc-open])'; // the page's own quote buttons
let bad = 0; const check = (ok, what) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'FAIL ') + what); };

(async () => {
  const b = await chromium.launch();
  async function visit(url, o = {}) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, reducedMotion: 'reduce', hasTouch: true });
    const p = await ctx.newPage(); p.setDefaultTimeout(8000); p.sent = []; p.errors = []; p.px = 0;
    p.on('pageerror', e => p.errors.push(e.message));
    await p.addInitScript(() => { window.__b = []; Navigator.prototype.sendBeacon = (u, d) => { d.text().then(t => window.__b.push(JSON.parse(t))); return true; }; });
    await p.route('**/*', async r => {
      const q = r.request(), u = new URL(q.url());
      if (u.origin === SITE) {
        if (o.breakEmbed && u.pathname.startsWith('/qqc-embed')) return r.fulfill({ status: 404, body: 'no' });
        let f = path.join(ROOT, u.pathname); if (u.pathname.endsWith('/')) f += 'index.html';
        return fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: TYPES[f.split('.').pop()] || 'text/plain' }) : r.fulfill({ status: 404, body: '' });
      }
      const h = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' };
      if (q.method() === 'OPTIONS') return r.fulfill({ status: 200, headers: h });
      if (u.host === 'api.web3forms.com') return r.fulfill({ headers: h, json: { success: true } });
      if (u.pathname === '/px') { p.px++; return r.fulfill({ status: 200, body: '' }); }
      if (u.pathname === '/api/next-openings') return r.fulfill({ headers: h, json: { ok: true, away: [], openings: [
        { date: '2027-01-05', slot: '13:00', label: 'Tue, Jan 5', time: '1:00 PM' }, { date: '2027-01-06', slot: '13:00', label: 'Wed, Jan 6', time: '1:00 PM' }] } });
      if (u.pathname === '/api/book' || u.pathname === '/submit') { p.sent.push([u.pathname, q.postDataJSON()]); return r.fulfill({ headers: h, json: { ok: true, status: 'pending' } }); }
      return r.abort();
    });
    await p.goto(SITE + url, { waitUntil: 'load' });
    return p;
  }
  const embed = async (p, sel) => { await p.click(sel); await p.waitForSelector('.qw.ready'); return p.frames().find(f => f !== p.mainFrame()); };
  const VAL = { sedan: 0, suv: 40, van: 80 };
  const toPrice = async (f, svc, cond, addon) => {
    await f.click(`#services [data-name="${svc}"], #qqHeroFull[data-name="${svc}"]`); await f.click('#qqNext2');
    await f.click(`#step3 [data-value="${cond}"]`); await f.click('#qqNext3');
    if (addon) await f.click('#step4 .chip');
    await f.click('#qqNext4'); await f.waitForSelector('#step5.show'); await f.waitForTimeout(700);
    return (await f.textContent('#qqAmount')).trim();
  };
  const events = p => p.evaluate(() => dataLayer.map(a => [].slice.call(a)).filter(a => a[0] === 'event').map(a => [a[1], a[2] || {}]));

  // 1. Same price as the homepage, all three sizes and services.
  await Promise.all([['sedan', 'Full Detail', 0], ['suv', 'Interior Detail', 30], ['van', 'Exterior Detail', 60], ['suv', 'Full Detail', 60, 1]].map(async ([v, s, c, a]) => {
    const [e, h] = await Promise.all([visit(PAGE), visit('/')]);
    const f = await embed(e, `[data-qqc-open="${v}"]`);
    await h.click(`#step1 [data-value="${VAL[v]}"]`);
    await f.waitForSelector('#step2.show'); await h.waitForSelector('#step2.show');
    const [x, y] = await Promise.all([toPrice(f, s, c, a), toPrice(h, s, c, a)]);
    check(x === y && /^\$\d{3}/.test(x), `${v} ${s} +${c}${a ? ' + an extra' : ''}: embed ${x}, homepage ${y}`);
    await e.context().close(); await h.context().close();
  }));

  // 1b. Every element looks like the homepage's. A style that lives outside the
  // homepage's calculator block doesn't come along (the icons went solid black).
  { const look = f => f.evaluate(() => [...document.querySelectorAll('#qqcCard *')].filter(e => !/^(STYLE|SCRIPT)$/.test(e.tagName)).map(e => {
      const c = getComputedStyle(e); return e.tagName + '.' + (e.getAttribute('class') || '') + '#' + e.id + ' ' + ['color', 'fill', 'stroke', 'fontSize', 'fontFamily', 'fontWeight', 'lineHeight', 'textAlign', 'display', 'marginTop', 'marginBottom', 'paddingTop', 'backgroundColor', 'textDecorationLine', 'position'].map(k => k + ':' + c[k]).join(';'); }));
    const [e, h] = await Promise.all([visit(PAGE), visit('/')]); const f = await embed(e, OTHER);
    const [x, y] = await Promise.all([look(f), look(h)]); const d = x.filter((s, i) => s !== y[i]);
    check(x.length === y.length && !d.length, `${x.length} elements styled like the homepage's` + (d.length ? ': ' + d[0] : ''));
    await e.context().close(); await h.context().close(); }

  // 2. Book a time.
  { const p = await visit(PAGE + '?utm_source=test');
    const f = await embed(p, '[data-qqc-open="suv"]'); await f.waitForSelector('#step2.show');
    await toPrice(f, 'Full Detail', 0);
    await f.click('#qqPickTime'); await f.click('[data-bk]');
    await f.fill('#qqBName', 'Test Person'); await f.fill('#qqBPhone', '4255550100');
    await f.selectOption('#qqBTown', { index: 1 }); await f.fill('#qqBStreet', '1 Test St'); await f.click('#qqBookBtn');
    await f.waitForSelector('#step6.show');
    const [where, d] = p.sent[0] || [];
    check(where === '/api/book' && d.size === 'suv' && d.estimate === 409, `booking request: ${where} ${d && d.size} $${d && d.estimate}`);
    check(d.consent.page === SITE + PAGE + '?utm_source=test', 'booking says which page: ' + d.consent.page);
    check(!!d.vid && d.vid === await p.evaluate(() => MD_VID), 'booking carries the visitor id');
    await p.waitForTimeout(1500);
    const ev = await events(p), n = k => ev.filter(e => e[0] === k).length;
    check(n('qqc_submission') === 1, 'one qqc_submission in GA4: ' + n('qqc_submission'));
    check(ev.filter(e => e[0] === 'conversion').length === 1, 'one Google Ads conversion');
    check(p.px === 1, 'visit counted once: ' + p.px);
    const bs = await p.evaluate(() => __b), l = bs.flatMap(x => x.e.map(y => y.l));
    check(bs.every(x => x.p === PAGE), 'Journey files it under ' + PAGE);
    check(l.includes('Quote form, step 2') && l.includes('Saw their quote') && l.includes('BOOKED online'), 'Journey has the steps');
    check(l.some(x => /^Started typing/.test(x)) && l.some(x => /Interior|Full/.test(x)), 'Journey has taps and fields inside the calculator');
    check(!p.errors.length, 'no script errors ' + p.errors.join(' | ')); await p.context().close(); }

  // 3. Text me this quote, then a tapped call inside the calculator.
  { const p = await visit(PAGE); const f = await embed(p, '[data-qqc-open="sedan"]'); await f.waitForSelector('#step2.show');
    await toPrice(f, 'Exterior Detail', 0); await f.click('#step5 [data-role="text-instead"]');
    await f.fill('#qqPhone', '4255550100'); await f.click('#qqSubmitBtn'); await f.waitForSelector('#step6.show');
    const [where, d] = p.sent[0] || [];
    check(where === '/submit' && d.total === 199 && d.consent.page === SITE + PAGE, `text me this quote: ${where} $${d && d.total} from ${d && d.consent.page}`);
    await f.evaluate(() => { const a = document.querySelector('#step6 a.call'); a.addEventListener('click', e => e.preventDefault()); a.click(); });
    check((await events(p)).some(e => e[0] === 'phone_click'), 'a call tapped inside counts as a call'); await p.context().close(); }

  // 4. Closing, Back, coming back, and the page's other quote buttons.
  { const p = await visit(PAGE); const y0 = await p.evaluate(() => scrollY);
    const f = await embed(p, '[data-qqc-open="van"]'); await f.waitForSelector('#step2.show');
    await p.goBack(); await p.waitForTimeout(200);
    check(!await p.isVisible('.qw') && p.url() === SITE + PAGE, 'Back closes it and stays on the page');
    await p.click(OTHER); await p.waitForTimeout(200);
    check(await p.isVisible('.qw') && await f.isVisible('#step2'), 'reopening keeps their place');
    await p.click('.qw-x'); await p.waitForTimeout(200); check(!await p.isVisible('.qw'), 'X closes it');
    await p.click('[data-qqc-open="sedan"]'); await p.waitForTimeout(500);
    check(await f.evaluate(() => document.querySelector('#step1 .sel').dataset.value) === '0', 'picking another car switches to it');
    await p.keyboard.press('Escape'); await p.waitForTimeout(200); check(!await p.isVisible('.qw'), 'Escape closes it');
    check(!p.errors.length, 'no script errors ' + p.errors.join(' | ')); await p.context().close(); }

  // 5. Door hanger visit; a broken embed; the embed opened on its own.
  { const p = await visit(PAGE + '?utm_source=doorhanger'); await p.evaluate(() => 0);
    const f = await embed(p, '[data-qqc-open="sedan"]'); await f.waitForSelector('#step2.show'); await toPrice(f, 'Full Detail', 0);
    const live = Date.now() < Date.UTC(2027, 0, 1, 8);
    check(/Rain-Ready/.test(await f.innerText('#qqBreakdown')) === live, 'door hanger extras ' + (live ? 'kept' : 'over')); await p.context().close(); }
  { const p = await visit(PAGE, { breakEmbed: true }); await p.click('[data-qqc-open="sedan"]'); await p.waitForURL(SITE + '/#booking', { timeout: 5000 }).catch(() => {});
    check(p.url() === SITE + '/#booking', 'if it cannot load they get the homepage calculator'); await p.context().close(); }
  { const p = await visit('/qqc-embed/'); await p.waitForURL(SITE + '/#booking', { timeout: 5000 }).catch(() => {});
    check(p.url() === SITE + '/#booking', 'opened on its own it goes to the homepage'); await p.context().close(); }
  await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
