// The saved quote (homepage and town-page calculator) and the maintenance
// page's computer form, with every outside request faked: nothing is sent.
//   NODE_PATH=$(npm root -g) node tools/quote-memory-test.cjs
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..'), SITE = 'https://mikeysdetailing.com';
const TYPES = { html: 'text/html', js: 'text/javascript', css: 'text/css', webp: 'image/webp', png: 'image/png', svg: 'image/svg+xml' };
let bad = 0; const check = (ok, what) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'FAIL ') + what); };
(async () => {
  const b = await chromium.launch();
  const context = async (o = {}) => {
    const c = await b.newContext({ viewport: { width: 390, height: 780 }, reducedMotion: 'reduce', ...o });
    c.sent = []; c.errors = [];
    c.on('page', p => p.on('pageerror', e => c.errors.push(e.message)));
    await c.route('**/*', r => {
      const q = r.request(), u = new URL(q.url()), h = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' };
      if (u.origin === SITE) {
        let f = path.join(ROOT, u.pathname); if (u.pathname.endsWith('/')) f += 'index.html';
        return fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: TYPES[f.split('.').pop()] || 'text/plain' }) : r.fulfill({ status: 404, body: '' });
      }
      if (q.method() === 'OPTIONS') return r.fulfill({ status: 200, headers: h });
      if (u.host === 'api.web3forms.com') return r.fulfill({ headers: h, json: { success: !o.fail } });
      if (u.pathname === '/api/next-openings') return r.fulfill({ headers: h, json: { ok: true, away: [], openings: [{ date: '2027-01-05', slot: '13:00', label: 'Tue, Jan 5', time: '1:00 PM' }] } });
      if (u.pathname === '/api/book' || u.pathname === '/submit') { c.sent.push([u.pathname, q.postDataJSON()]); return r.fulfill({ headers: h, json: { ok: !o.fail, status: 'pending' } }); }
      return r.abort();
    });
    return c;
  };
  const go = async (c, url) => { const p = await c.newPage(); p.setDefaultTimeout(8000); await p.goto(SITE + url, { waitUntil: 'load' }); return p; };
  const amount = async f => { await f.waitForSelector('#step5.show'); await f.waitForTimeout(900); return (await f.textContent('#qqAmount')).trim(); };
  const quote = async f => { // SUV, Full Detail, Needs Work, exterior polish: 369 + 40 + 30 + 30
    if (!await f.isVisible('#step2.show')) await f.click('#step1 [data-value="40"]');
    await f.click('#qqHeroFull'); await f.click('#qqNext2');
    await f.click('#step3 [data-value="30"]'); await f.fill('#qqYmm', '2019 RAV4'); await f.fill('#qqNotes', 'dog hair'); await f.click('#qqNext3');
    await f.click('#step4 [data-name="Exterior Polish"]'); await f.click('#qqNext4'); return amount(f);
  };
  const saved = p => p.evaluate(() => localStorage.getItem('md_quote'));
  await Promise.all([
    (async () => { const c = await context(); let p = await go(c, '/');
      check(!await p.isVisible('#qqBack'), 'first visit: no saved-quote line');
      check(await quote(p) === '$469', 'quoted $469'); check(!await p.isVisible('#qqBack'), 'line stays off the price screen');
      check(!/phone|name|street/i.test(Object.keys(JSON.parse(await saved(p))).join()), 'no name, number or street saved');
      await p.close(); p = await go(c, '/');
      check(/still here: \$469/.test(await p.textContent('#qqBack')) && await p.isVisible('#qqBack'), 'next visit: ' + (await p.innerText('#qqBack')).replace(/\s+/g, ' '));
      await p.click('[data-role="back-to-quote"]');
      check(await amount(p) === '$469', 'reopens on the same price');
      check(/Exterior Polish/.test(await p.textContent('#qqBreakdown')) && /dog hair/.test(await p.textContent('#qqBreakdown')) && /RAV4/.test(await p.textContent('#qqPriceTitle')), 'extra, note and car came back');
      await p.click('#qqPickTime'); await p.click('[data-bk]');
      await p.fill('#qqBName', 'Test'); await p.fill('#qqBPhone', '4255550100'); await p.selectOption('#qqBTown', { index: 1 }); await p.fill('#qqBStreet', '1 Test St'); await p.click('#qqBookBtn');
      await p.waitForSelector('#step6.show');
      check(c.sent[0][1].estimate === 469 && c.sent[0][1].size === 'suv' && !await saved(p), 'booked at $469, saved quote cleared');
      check(!c.errors.length, 'no page errors ' + c.errors.join()); })(),
    (async () => { const c = await context(); let p = await go(c, '/'); const at = (o) => p.evaluate(o => localStorage.setItem('md_quote', JSON.stringify(o)), o);
      const now = Date.now(), q = { at: now, v: 80, c: 60, s: ['Interior Detail'], a: ['Carpet Shampoo'], ymm: '', notes: '', also: '' };
      const seen = async o => { await at(o); await p.reload(); return await p.isVisible('#qqBack') ? (await p.textContent('#qqBackAmt')) : 'none'; };
      check(await seen(q) === '$409', 'price comes from today\'s book: $409');
      check(await seen({ ...q, at: now - 31 * 864e5 }) === 'none', '31 days old: gone');
      check(await seen({ ...q, s: ['Old Thing'] }) === 'none', 'retired service: not offered');
      check(await seen({ junk: 1 }) === 'none', 'garbage: not offered');
      await seen(q); await p.click('[data-role="forget-quote"]');
      check(!await p.isVisible('#qqBack') && !await saved(p) && await p.isVisible('#step1.show'), 'Start over clears it');
      await seen(q); await p.click('#step1 [data-value="0"]'); await p.waitForSelector('#step2.show'); check(await p.isVisible('#qqBack'), 'still offered on step 2');
      await p.click('#qqHeroFull'); await p.click('#qqNext2'); check(!await p.isVisible('#qqBack'), 'gone from step 3');
      check(!c.errors.length, 'no page errors ' + c.errors.join()); })(),
    (async () => { const c = await context(); let p = await go(c, '/everett/');
      const open = async v => { await p.click(`[data-qqc-open="${v}"]`); await p.waitForSelector('.qw.ready'); return p.frames().find(f => f !== p.mainFrame()); };
      let f = await open('suv'); await f.waitForSelector('#step2.show'); await quote(f);
      p = await go(c, '/'); check(await p.isVisible('#qqBack'), 'quoted on Everett, offered on the homepage');
      p = await go(c, '/monroe/'); f = await open('suv'); await f.waitForSelector('#step2.show');
      await f.click('[data-role="back-to-quote"]'); check(await amount(f) === '$469', 'and on Monroe, $469');
      await f.click('#qqPickTime'); await f.click('#step7.show [data-role="text-instead"]'); await f.fill('#qqPhone', '4255550100'); await f.click('#qqSubmitBtn'); await f.waitForSelector('#step6.show');
      check(c.sent[0][1].total === 469 && !await saved(p), 'sent as a text quote, saved quote cleared');
      check(!c.errors.length, 'no page errors ' + c.errors.join()); })(),
    (async () => { const c = await context(); await c.addInitScript(() => { if (location.hostname) Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } }); });
      const p = await go(c, '/'); check(await quote(p) === '$469', 'storage blocked: calculator still works'); })(),
    (async () => { const c = await context(); let p = await go(c, '/?utm_source=doorhanger'); const a = await quote(p); await p.close();
      p = await go(c, '/'); await p.click('[data-role="back-to-quote"]');
      const again = await amount(p), t = await p.textContent('#qqBreakdown'), live = Date.now() < Date.UTC(2027, 0, 1, 8);
      check(again === a && /Rain-Ready/.test(t) === live, 'door hanger visitor comes back to the same ' + a + (live ? ' with the free extras' : '')); })(),
    ...[[1280, false, false], [1280, false, true], [390, true, false]].map(async ([w, touch, fail]) => {
      const c = await context({ viewport: { width: w, height: 900 }, hasTouch: touch, isMobile: touch, fail }); const p = await c.newPage(); p.setDefaultTimeout(8000);
      await p.clock.setFixedTime(new Date('2026-12-26T20:00:00Z')); // a Saturday: the offer is only open Fri to Mon
      await p.goto(SITE + '/mobile-auto-maintenance/', { waitUntil: 'load' });
      const form = await p.isVisible('#mkoForm'), sms = await p.isVisible('.mko__sms');
      if (touch) return check(!form && sms, 'maintenance on a phone: text button, no form');
      check(form && !sms, 'maintenance on a computer: form, no text button');
      await p.click('#mkoSend'); check(/valid cell/.test(await p.textContent('#mkoErr')) && !c.sent.length, 'no number: asks for it, sends nothing');
      await p.fill('#mkoName', 'Test'); await p.fill('#mkoPhone', '(425) 555-0100'); await p.fill('#mkoCar', '2019 RAV4'); await p.click('#mkoSend');
      if (fail) { await p.waitForFunction(() => /go through/.test(document.getElementById('mkoErr').textContent)); return check(await p.isEnabled('#mkoSend') && !await p.isVisible('#mkoDone'), 'send fails: says so, button comes back'); }
      await p.waitForSelector('#mkoDone:visible'); const d = c.sent[0][1];
      check(d.smsConsent === false && !('total' in d) && d.phone === '+14255550100' && d.vehicle === '2019 RAV4' && !await p.isVisible('#mkoForm'), 'sent with no total and no automatic text');
      check(!c.errors.length, 'no page errors ' + c.errors.join());
    }),
  ]);
  await b.close(); console.log(bad ? bad + ' FAILED' : 'all passed'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
