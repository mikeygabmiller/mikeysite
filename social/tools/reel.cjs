// Makes vertical before/after videos (1080x1920, silent) for YouTube Shorts,
// Instagram reels and Facebook reels, from cleared photos in social/photos/.
//
//   node reel.cjs            every video in REELS
//   node reel.cjs R01        just one
//
// Needs Playwright (NODE_PATH=$(npm root -g) if it isn't installed here) and
// ffmpeg. Silent on purpose: there's no music here we have the rights to use.
// Only before/after pairs of the SAME car, shot from the same spot. The words
// follow CLAUDE.md: facts table, his voice, no em dashes, no AI pictures.
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const REELS = [
  { id: 'R01', before: 'backseat-before.jpg', after: 'backseat-after.jpg', posB: '40% 50%', posA: '40% 50%',
    hook: 'This is how the back seat came in.', reveal: 'Same back seat when I was done.', close: "No judgment. I've seen everything.",
    title: 'Back seat before and after | Mobile detailing Snohomish, WA',
    caption: `Same back seat, before and after.

Crumbs in every seam, sticks and wrappers on the floor. If yours looks like the before, no judgment. I've seen everything.` },
];

const SOCIAL = path.join(__dirname, '..');
const FPS = 30, WIPE = 3.0, WIPED = 4.0, END = 7.4, TOTAL = 10;
const data = (f, type) => `data:${type};base64,${fs.readFileSync(path.join(SOCIAL, f)).toString('base64')}`;

const html = r => `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Outfit;src:url(${data('fonts/outfit-latin.woff2', 'font/woff2')});font-weight:100 900}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#0e0e0f;font-family:Outfit;color:#fff;position:relative}
.p,.f{position:absolute;inset:0}
.f img{width:100%;height:100%;object-fit:cover;transform-origin:45% 60%;will-change:transform}
/* Text stays out of the top 220px and bottom 420px, where the apps put buttons. */
.t{position:absolute;left:70px;right:150px;top:240px;font-weight:800;font-size:88px;line-height:1.08;letter-spacing:-1px}
.t span{background:#0e0e0f;padding:6px 22px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.chip{position:absolute;left:70px;top:1330px;font-weight:800;font-size:50px;padding:12px 32px;border-radius:14px}
#line{position:absolute;top:0;bottom:0;width:10px;margin-left:-5px;background:#fff}
#e{background:#0e0e0f;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px 180px}
#e img{width:760px}
#e h1{font-size:76px;line-height:1.12;font-weight:800;margin-top:80px}
#e p{font-size:48px;line-height:1.35;margin-top:36px;color:#ddd}
#e b{display:block;margin-top:56px;background:#E31924;border-radius:18px;padding:22px 40px;font-size:52px}
</style>
<div class="f" id="b"><img src="${data('photos/' + r.before, 'image/jpeg')}" style="object-position:${r.posB}">
<div class="t"><span>${r.hook}</span></div><div class="chip" style="background:#0e0e0f">Before</div></div>
<div class="f" id="a"><img src="${data('photos/' + r.after, 'image/jpeg')}" style="object-position:${r.posA}">
<div class="t"><span>${r.reveal}</span></div><div class="chip" style="background:#E31924">After</div></div>
<div id="line"></div>
<div class="p" id="e"><img src="${data('brand/logo.svg', 'image/svg+xml')}"><h1>${r.close}</h1>
<p>I come to you. Based in Snohomish, WA.</p><b>mikeysdetailing.com</b></div>
<script>
const $=i=>document.getElementById(i),c=x=>Math.max(0,Math.min(1,x)),ease=x=>x*x*(3-2*x);
window.seek=t=>{
  const w=ease(c((t-${WIPE})/${WIPED - WIPE}))*100;
  $('b').querySelector('img').style.transform='scale('+(1+.09*c(t/${WIPED}))+')';
  $('a').querySelector('img').style.transform='scale('+(1.09-.09*c((t-${WIPE})/${END - WIPE}))+')';
  $('a').style.clipPath='inset(0 '+(100-w)+'% 0 0)';
  $('line').style.left=w+'%';$('line').style.opacity=w>0&&w<100?1:0;
  $('e').style.opacity=ease(c((t-${END})/.4));
}</script>`;

async function make(browser, r) {
  const out = path.join(SOCIAL, 'videos', r.id + '.mp4');
  const n = FPS * TOTAL, workers = 4, frames = new Array(n);
  await Promise.all([...Array(workers).keys()].map(async k => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    await page.setContent(html(r));
    await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode())); });
    for (let i = k; i < n; i += workers) {
      await page.evaluate(t => window.seek(t), i / FPS);
      frames[i] = await page.screenshot({ type: 'jpeg', quality: 92 });
    }
    await page.close();
  }));
  // A silent audio track, because some apps reject a video with no audio at all.
  // No B-frames and no edit list: Instagram's upload rules refuse edit lists.
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p',
    '-c:v', 'libx264', '-bf', '0', '-crf', '21', '-maxrate', '3500k', '-bufsize', '7000k', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', '-use_editlist', '0', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((ok, no) => ff.on('close', c => (c ? no(new Error('ffmpeg exit ' + c)) : ok())));
  for (const f of frames) if (!ff.stdin.write(f)) await new Promise(d => ff.stdin.once('drain', d));
  ff.stdin.end();
  await done;
  const mb = fs.statSync(out).size / 1e6;
  if (mb > 5) throw new Error(`${r.id} is ${mb.toFixed(1)} MB; Make's free plan stops at 5`);
  console.log(`${r.id}  ${TOTAL}s  ${mb.toFixed(1)} MB  ${out}`);
}

module.exports = { REELS };
if (require.main === module) (async () => {
  const only = process.argv.slice(2);
  fs.mkdirSync(path.join(SOCIAL, 'videos'), { recursive: true });
  const { chromium } = require('playwright'); // here, so queue.cjs can read REELS without it
  const browser = await chromium.launch();
  for (const r of REELS) if (!only.length || only.includes(r.id)) await make(browser, r);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
