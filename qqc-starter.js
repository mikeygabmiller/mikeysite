/* The quote starter: "What are you driving?" near the top of a page, and the
   calculator opening over that page when one is tapped.
   Mikey, 2026-12-21: the quote calculator should be the main thing on every
   selling page, as an embed, with the homepage keeping its own built in.
   - The calculator is /qqc-embed/, made from the homepage's by
     tools/qqc-embed.py. It loads on the first tap, never with the page.
   - Every other quote link on the page (href ending #booking) opens it too.
   - If it can't load, the visitor goes to the homepage's calculator instead. */
(function () {
  var FALLBACK = '/#booking', box, frame, ready = false, want = '', opener, timer;

  var css = '.qs{max-width:560px;margin:0 auto 32px;padding:20px 16px 18px;background:#1c1c1e;border:2px solid #C8102E;border-radius:18px;box-shadow:0 0 34px rgba(200,16,46,.28);text-align:center;scroll-margin-top:90px}' +
    '.qs .qs-title{font-size:23px;font-weight:900;line-height:1.2;color:#fff;margin:0}' +
    '.qs .qs-sub{font-size:15px;color:#c2c2c2;margin:4px 0 14px}' +
    '.qs-row{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}' +
    '.qs-pick{display:flex;flex-direction:column;align-items:center;gap:2px;min-width:0;padding:14px 4px 12px;background:#C8102E;border-radius:13px;color:#fff;text-decoration:none;line-height:1.2;-webkit-tap-highlight-color:transparent;transition:background .15s,transform .15s}' +
    '.qs-pick:hover{background:#a90d27}.qs-pick:active{transform:scale(.97)}.qs-pick:focus-visible{outline:3px solid #fff;outline-offset:2px}' +
    '.qs-pick svg{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;margin-bottom:4px}' +
    '.qs-pick b{font-size:15.5px;font-weight:800}.qs-pick span{font-size:12px}' +
    '@media(max-width:400px){.qs{padding:16px 10px 12px}.qs .qs-sub{margin-bottom:11px}.qs-row{gap:7px}.qs-pick{padding:11px 2px 10px}.qs-pick b{font-size:14px;white-space:nowrap}.qs-pick span{font-size:11px}}' +
    '.qw{position:fixed;inset:0;z-index:100000;display:none;align-items:center;justify-content:center;background:rgba(0,0,0,.78)}' +
    '.qw.on{display:flex}' +
    '.qw-in{display:flex;flex-direction:column;width:100%;height:100%;background:#1c1c1e;overflow:hidden}' +
    '.qw-bar{display:flex;align-items:center;justify-content:space-between;flex:none;padding:6px 8px 6px 18px;padding-top:calc(6px + env(safe-area-inset-top,0px));border-bottom:1px solid rgba(255,255,255,.12);color:#fff;font-weight:800;font-size:16px}' +
    '.qw-x{width:44px;height:44px;border:0;border-radius:50%;background:none;color:#fff;font-size:28px;line-height:1;cursor:pointer}.qw-x:hover{background:#38383b}.qw-x:focus-visible{outline:3px solid #C8102E}' +
    '.qw-body{position:relative;flex:1;min-height:0}.qw-body iframe{position:absolute;inset:0;width:100%;height:100%;border:0;opacity:0}.qw.ready iframe{opacity:1}' +
    '.qw-wait{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#c2c2c2;font-size:16px}.qw.ready .qw-wait{display:none}' +
    '@media(min-width:700px){.qw-in{width:520px;height:min(780px,calc(100vh - 48px));border-radius:22px;border:1px solid rgba(255,255,255,.16)}}' +
    'html.qw-lock,html.qw-lock body{overflow:hidden}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function build() {
    box = document.createElement('div');
    box.className = 'qw';
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Quote calculator');
    box.innerHTML = '<div class="qw-in"><div class="qw-bar"><span>Your quote</span><button type="button" class="qw-x" aria-label="Close the quote calculator">&times;</button></div>' +
      '<div class="qw-body"><div class="qw-wait" role="status">Loading the calculator&hellip;</div></div></div>';
    document.body.appendChild(box);
    box.querySelector('.qw-x').addEventListener('click', close);
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    frame = document.createElement('iframe');
    frame.title = 'Quote calculator';
    frame.addEventListener('load', function () {
      var w = frame.contentWindow, ok = false;
      try { ok = !!(w.QQCPick && w.MikeyQQC); } catch (e) {}
      if (!ok) return giveUp();
      clearTimeout(timer); ready = true;
      if (want) w.QQCPick(want);
      w.addEventListener('keydown', esc);
      box.classList.add('ready');
      if (box.classList.contains('on')) w.focus();
    });
    timer = setTimeout(giveUp, 12000);
    frame.src = '/qqc-embed/';
    box.querySelector('.qw-body').appendChild(frame);
  }
  function giveUp() {
    clearTimeout(timer);
    if (ready) return;
    if (box.classList.contains('on')) { location.href = FALLBACK; return; }
    // They closed it before it loaded: throw it away so the next tap tries again.
    box.remove(); box = null;
  }
  function esc(e) { if (e.key === 'Escape') close(); }

  function open(v, from) {
    want = v || ''; opener = from;
    if (!box) build();
    else if (ready && want) frame.contentWindow.QQCPick(want);
    box.classList.add('on');
    document.documentElement.classList.add('qw-lock');
    // A phone's Back button should close the calculator, not leave the page.
    history.pushState({ qqc: 1 }, '');
    if (typeof gtag === 'function') gtag('event', 'qqc_open', { vehicle: want || 'none', page: location.pathname });
    if (window.MDTrack) window.MDTrack('Opened the quote calculator', want || 'no car picked yet');
    box.querySelector('.qw-x').focus();
  }
  // Closing keeps the frame, so someone who comes back is where they left off.
  function hide() {
    if (!box || !box.classList.contains('on')) return;
    box.classList.remove('on');
    document.documentElement.classList.remove('qw-lock');
    if (opener && opener.focus) opener.focus({ preventScroll: true });
  }
  function close() {
    if (history.state && history.state.qqc) history.back(); // popstate hides it
    else hide();
  }
  window.addEventListener('popstate', hide);
  document.addEventListener('keydown', function (e) { if (box && box.classList.contains('on')) esc(e); });

  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || !e.target.closest) return;
    var a = e.target.closest('[data-qqc-open],a[href$="#booking"]');
    if (!a) return;
    e.preventDefault();
    open(a.getAttribute('data-qqc-open'), a);
  });
})();
