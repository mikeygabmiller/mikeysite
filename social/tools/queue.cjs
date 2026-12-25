// Writes social/queue.json: what goes out on which day. The Make.com scenario
// "Social publisher" reads that file from GitHub every evening at 6:30 PM
// Pacific and posts the entries dated today that are approved.
//
// Run after `npm run render` (it reads posts/posts.json, which render writes):
//   npm run queue
//
// Rules this schedule keeps (social/PLAYBOOK.md):
//   - Tuesday, Thursday and Sunday evenings. Launch day is all three pinned
//     posts at once.
//   - At most one ask in any four posts, never two asks in a row.
//   - Seasonal posts go up while they're true: wipers and headlights before the
//     clocks go back on Nov 1, cup holders in Halloween week.
//   - An offer or anything that sells (W06 gift cards) waits for
//     Mikey's yes no matter what.
//
// Nothing posts until its id is in APPROVED. Mikey approves in the Claude chat;
// Claude adds the ids here, reruns this, and merges.

const fs = require('fs');
const path = require('path');
const { REELS } = require('./reel.cjs');

const SOCIAL = path.join(__dirname, '..');
const RAW = 'https://raw.githubusercontent.com/mikeygabmiller/mikeysite/main/social/posts/';

const SCHEDULE = [
  ['2026-10-11', 'P01'], ['2026-10-11', 'P02'], ['2026-10-11', 'P03'], // launch, pin all three
  ['2026-10-13', 'W01'], ['2026-10-15', 'P13'], ['2026-10-18', 'P06'],
  ['2026-10-20', 'W02'], ['2026-10-22', 'W03'], ['2026-10-25', 'P04'],
  ['2026-10-27', 'P15'], ['2026-10-29', 'P16'], ['2026-11-01', 'P12'],
  // Nothing was approved for November, so nothing went out until the gift card
  // post on Dec 1. Rebuilt 2026-12-21: one before/after, one tip, one flexible a week.
  ['2026-12-01', 'W06'],
  ['2026-12-27', 'W09'], ['2026-12-29', 'N01'], ['2026-12-31', 'P18'],
  ['2027-01-03', 'W08'], ['2027-01-05', 'P07'], ['2027-01-07', 'N02'],
  ['2027-01-10', 'W04'], ['2027-01-12', 'P11'], ['2027-01-14', 'B15'],
  ['2027-01-17', 'P14'], ['2027-01-19', 'N03'], ['2027-01-21', 'P08'],
  // Checked and ready for after that: P05, P09, P17, W05, W07, B06. P10 waits for spring.
];

// Ids Mikey has said yes to.
// 2026-10-09: "I approve" for the first three weeks (Oct 11 to Nov 1).
const APPROVED = new Set([
  'P01', 'P02', 'P03', 'W01', 'P13', 'P06', 'W02', 'W03', 'P04', 'P15', 'P16', 'P12',
  // 2026-11-25: the gift card bonus, Black Friday (Mikey's yes to the deal).
  'W06',
  // 2026-12-21: Mikey said "approved" to the Dec 27 to Jan 21 batch, then
  // "yes post. it was mold" (the steering wheel in N01).
  'W09', 'N01', 'P18', 'W08', 'P07', 'N02', 'W04', 'P11', 'B15', 'P14', 'N03', 'P08',
]);

// Google Business Profile posts, by their number in outreach/GBP-POSTS.md.
// Only posts with a "**Goes up:**" line are read (9 on); 1 to 8 were scheduled
// on the profile by hand. Mikey, 2026-10-09: four a week "without me doing
// anything", so an Update posts on its own once it passes the checks below.
// Only an Offer-type post, or one that sells something new (gift cards), needs
// its number here.
// 2026-11-25: Mikey's yes to the gift card bonus (posts 12, 36, 37).
const GBP_APPROVED = new Set([12, 36, 37]);
const GBP_DAYS = [0, 1, 3, 5]; // Sun, Mon, Wed, Fri
const GBP_HAND_SCHEDULED_UNTIL = '2026-11-30'; // Mondays up to here are posts 1 to 8
// Claims and words that never go in a post (CLAUDE.md facts and Voice).
const GBP_BANNED = [
  /\blicen[sc]ed\b/i, /\binsured\b/i, /\binsurance\b/i, /\bLynnwood\b/i, /\bEdmonds\b/i,
  /\bdeposit (is )?required\b/i, /12 cars/i, /limited spots/i, /\bclean club\b/i,
  /\b(seamless|elevate|unlock|transform|jaw-dropping)\b/i,
];

// Videos (tools/reel.cjs makes them into social/videos/). Each goes to YouTube
// Shorts, an Instagram reel and a Facebook reel. Every one waits for Mikey's yes.
const VIDEO_RAW = RAW.replace('/posts/', '/videos/');
const VIDEO_SCHEDULE = [
  ['2026-12-24', 'R01'],
];
const VIDEO_APPROVED = new Set([
  'R01', // Mikey, 2026-12-24: "post one now" (was Jan 2)
]);
const VIDEO_TAGS = '#mobiledetailing #cardetailing #snohomishcounty';

// These sell something, so they need his yes even after the first month.
const NEEDS_YES = new Set(['W06']);

// What PLAYBOOK.md section 4 counts as an ask: the offer, the guarantee, how
// booking works, reviews, the map, and the winter-spigot reminder.
const ASK_PILLARS = new Set(['Ask', 'Offer', 'Trust']);
const ASK_IDS = new Set(['B09', 'B10', 'B11', 'W08']);

// The Rain-Ready offer ends December 31, 2026 (CLAUDE.md, Offers and countdowns).
const RR_LAST_DAY = '2026-12-31';

const posts = JSON.parse(fs.readFileSync(path.join(SOCIAL, 'posts', 'posts.json'), 'utf8'));
const byId = Object.fromEntries(posts.map(p => [p.id, p]));

const errors = [];
const seen = new Set();
const out = SCHEDULE.map(([date, id], i) => {
  const p = byId[id];
  if (!p) { errors.push(`${id}: not in posts.json`); return null; }
  if (seen.has(id)) errors.push(`${id}: scheduled twice`);
  seen.add(id);
  const d = new Date(date + 'T12:00:00Z');
  if (![0, 2, 4].includes(d.getUTCDay())) errors.push(`${id}: ${date} isn't a Tue, Thu or Sun`);
  for (const f of p.images) {
    if (!fs.existsSync(path.join(SOCIAL, 'posts', f))) errors.push(`${id}: missing image ${f}`);
  }
  if (/\u2014/.test(p.ig + p.fb)) errors.push(`${id}: em dash in a caption`);
  if (p.ig.length > 2200) errors.push(`${id}: Instagram caption over 2,200 characters`);
  const urls = p.images.map(f => RAW + f);
  return {
    kind: 'social', date, id, title: p.title, pillar: p.pillar,
    ask: ASK_PILLARS.has(p.pillar) || ASK_IDS.has(id),
    pin: p.pin,
    needs_yes: NEEDS_YES.has(id),
    approved: APPROVED.has(id),
    carousel: urls.length > 1,
    ig_caption: p.ig,
    fb_caption: p.fb,
    ig_image: urls[0],
    ig_media: urls.map(u => ({ media_type: 'IMAGE', image_url: u })),
    fb_photos: urls.map(u => ({ type: 'url', url: u })),
    gbp: null,
  };
}).filter(Boolean);

// ---- Google Business Profile, parsed from outreach/GBP-POSTS.md ----
const GBP_FILE = path.join(SOCIAL, '..', 'outreach', 'GBP-POSTS.md');
const gbpMd = fs.readFileSync(GBP_FILE, 'utf8');
const gbp = [];
// Width and height of a JPEG, read from its header (no dependencies).
function jpegSize(file) {
  const b = fs.readFileSync(file);
  for (let i = 2; i < b.length;) {
    if (b[i] !== 0xff) { i++; continue; }
    const m = b[i + 1], len = b.readUInt16BE(i + 2);
    if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)];
    i += 2 + len;
  }
  return [0, 0];
}

for (const sec of gbpMd.split(/\n(?=## \d+\. )/).slice(1)) {
  const goes = sec.match(/\*\*Goes up:\*\* (\d{4}-\d{2}-\d{2})/);
  if (!goes) continue;
  const head = sec.match(/^## (\d+)\. [^·]*· ([^·]+) · (.+)/);
  const num = +head[1], type = head[2].trim(), title = head[3].trim();
  const photo = (sec.match(/\*\*Photo:\*\* `social\/photos\/([^`]+)`/) || [])[1];
  const url = (sec.match(/\*\*Button:\*\* Book → `([^`]+)`/) || [])[1];
  const text = (sec.match(/```\n([\s\S]*?)\n```/) || [])[1];
  const date = goes[1];
  const tag = `GBP ${num}`;
  if (!photo || !url || !text) { errors.push(`${tag}: needs a Photo, a Book button and a text block`); continue; }
  const dow = new Date(date + 'T12:00:00Z').getUTCDay();
  if (!GBP_DAYS.includes(dow)) errors.push(`${tag}: ${date} isn't a Mon, Wed, Fri or Sun`);
  if (dow === 1 && date <= GBP_HAND_SCHEDULED_UNTIL) errors.push(`${tag}: ${date} is a Monday already taken by a hand-scheduled post`);
  if (type !== 'Update' && type !== 'Offer') errors.push(`${tag}: type must be Update or Offer, not "${type}"`);
  if (text.length > 1500) errors.push(`${tag}: ${text.length} characters, Google's limit is 1,500`);
  if (/\(?\d{3}\)?[ .-]?\d{3}[ .-]\d{4}/.test(text)) errors.push(`${tag}: phone number in the text (Google rejects it)`);
  if (/\u2014/.test(text)) errors.push(`${tag}: em dash`);
  for (const re of GBP_BANNED) if (re.test(text)) errors.push(`${tag}: "${text.match(re)[0]}" can't go in a post`);
  if (/rain-ready/i.test(text) && date > RR_LAST_DAY) errors.push(`${tag}: mentions Rain-Ready after it ends`);
  const file = path.join(SOCIAL, 'photos', photo);
  if (!fs.existsSync(file)) errors.push(`${tag}: missing photo ${photo}`);
  else {
    const [w, h] = jpegSize(file);
    if (w / h < 1.2) errors.push(`${tag}: ${photo} is ${w}x${h}, too tall for Google's wide crop`);
  }
  const sells = type === 'Offer' || /gift card/i.test(text);
  gbp.push({
    kind: 'gbp', date, id: `GBP${num}`, title,
    approved: sells ? GBP_APPROVED.has(num) : true,
    needs_yes: sells,
    gbp: { summary: text, photo: RAW.replace('/posts/', '/photos/') + photo, url },
  });
}
gbp.sort((a, b) => a.date.localeCompare(b.date));
gbp.forEach((e, i) => {
  if (i && gbp[i - 1].date === e.date) errors.push(`${e.id}: same day as ${gbp[i - 1].id}`);
  const recent = gbp.slice(Math.max(0, i - 3), i).find(r => r.gbp.photo === e.gbp.photo);
  if (recent) errors.push(`${e.id}: same photo as ${recent.id}, less than three posts ago`);
});
for (const n of GBP_APPROVED) {
  if (!gbp.some(e => e.id === `GBP${n}`)) errors.push(`GBP ${n}: approved but not in GBP-POSTS.md`);
}

const videos = VIDEO_SCHEDULE.map(([date, id], i) => {
  const r = REELS.find(x => x.id === id);
  if (!r) { errors.push(`${id}: not in reel.cjs`); return null; }
  if (VIDEO_SCHEDULE.findIndex(v => v[1] === id) !== i) errors.push(`${id}: scheduled twice`);
  if (out.some(e => e.date === date)) errors.push(`${id}: ${date} already has an Instagram/Facebook post`);
  const file = path.join(SOCIAL, 'videos', id + '.mp4');
  if (!fs.existsSync(file)) errors.push(`${id}: missing video, run reel.cjs`);
  else if (fs.statSync(file).size > 5e6) errors.push(`${id}: over 5 MB, Make's free plan can't carry it`);
  const words = [r.title, r.caption, r.hook, r.reveal, r.close].join(' ');
  if (/\u2014/.test(words)) errors.push(`${id}: em dash`);
  if (/[<>]/.test(r.title + r.caption)) errors.push(`${id}: YouTube refuses < and >`);
  if (r.title.length > 100) errors.push(`${id}: title over YouTube's 100 characters`);
  for (const re of GBP_BANNED) if (re.test(words)) errors.push(`${id}: "${words.match(re)[0]}" can't go in a post`);
  return {
    kind: 'video', date, id, title: r.title, needs_yes: true, approved: VIDEO_APPROVED.has(id),
    video_url: VIDEO_RAW + id + '.mp4', video_file: id + '.mp4',
    ig_caption: `${r.caption}\n\nSee your exact price in 60 seconds, link in bio.\n\n${VIDEO_TAGS}`,
    fb_caption: `${r.caption}\n\nSee your exact price in 60 seconds: https://mikeysdetailing.com/#booking`,
    yt_description: `${r.caption}\n\nI come to you. Based in Snohomish, WA.\nSee your exact price in 60 seconds: https://mikeysdetailing.com/#booking\n\n${VIDEO_TAGS}`,
  };
}).filter(Boolean);
for (const id of VIDEO_APPROVED) if (!VIDEO_SCHEDULE.some(v => v[1] === id)) errors.push(`${id}: approved but not scheduled`);

// Today in Pacific time, as YYYY-MM-DD.
const todayIso = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles' }).format(new Date());

// One ask in any four posts, never two in a row. Judged on what's still to come:
// what already went out can't be moved.
const asks = out.map((e, i) => ({ e, i })).filter(x => x.e.ask);
for (let k = 1; k < asks.length; k++) {
  if (asks[k].e.date >= todayIso && asks[k].i - asks[k - 1].i < 4) errors.push(`asks too close: ${asks[k - 1].e.id}, ${asks[k].e.id}`);
}
for (const id of APPROVED) {
  if (!seen.has(id)) errors.push(`${id}: approved but not scheduled`);
}

if (errors.length) {
  console.error('queue.json NOT written:\n  ' + errors.join('\n  '));
  process.exit(1);
}

const all = out.concat(gbp, videos).sort((a, b) => a.date.localeCompare(b.date));
fs.writeFileSync(path.join(SOCIAL, 'queue.json'), JSON.stringify(all, null, 2) + '\n');
const approved = out.filter(e => e.approved).length;
console.log(`queue.json: ${out.length} Instagram/Facebook posts (${approved} approved), ${gbp.length} Google posts (${gbp.filter(e => e.approved).length} will post)`);

// Empty Google slots in the next 14 days (the weekly writer fills these).
const today = new Date(new Date().toLocaleString('en-US', { timeZone: 'America/Los_Angeles' }));
const taken = new Set(gbp.map(e => e.date));
const empty = [];
for (let d = 0; d < 14; d++) {
  const day = new Date(today.getFullYear(), today.getMonth(), today.getDate() + d);
  const iso = `${day.getFullYear()}-${String(day.getMonth() + 1).padStart(2, '0')}-${String(day.getDate()).padStart(2, '0')}`;
  if (!GBP_DAYS.includes(day.getDay()) || taken.has(iso)) continue;
  if (day.getDay() === 1 && iso <= GBP_HAND_SCHEDULED_UNTIL) continue;
  empty.push(iso);
}
console.log(empty.length ? `Google slots still empty in the next 14 days: ${empty.join(', ')}` : 'Google: every slot in the next 14 days is filled');
const waiting = gbp.filter(e => !e.approved).map(e => e.id);
if (waiting.length) console.log(`Google posts waiting for Mikey's yes: ${waiting.join(', ')}`);

// An unapproved post is skipped without a word (17 were, Nov 3 to Dec 13, 2026),
// so say which ones are waiting and when the approved ones run out.
const ahead = out.filter(e => e.date >= todayIso);
const socialWaiting = ahead.filter(e => !e.approved).map(e => `${e.id} (${e.date})`);
if (socialWaiting.length) console.log(`Instagram/Facebook posts waiting for Mikey's yes: ${socialWaiting.join(', ')}`);
const lastYes = ahead.filter(e => e.approved).pop();
console.log(lastYes ? `Instagram/Facebook: approved through ${lastYes.date}` : 'Instagram/Facebook: NOTHING approved from today on, so nothing will post');
const vWait = videos.filter(e => !e.approved && e.date >= todayIso).map(e => `${e.id} (${e.date})`);
console.log(`Videos: ${videos.length} scheduled${vWait.length ? `, waiting for Mikey's yes: ${vWait.join(', ')}` : ''}`);
