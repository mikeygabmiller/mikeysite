#!/usr/bin/env python3
"""Make the embeddable quote calculator from the homepage's.

Mikey, 2026-12-21: the calculator should be the main thing on every selling
page, as an embed, but the homepage keeps its own built in. So the homepage is
the master: this lifts its calculator into /qqc-embed/index.html, which
qqc-starter.js opens over a page. It also stamps the "What are you driving?"
starter into every page that has the two markers below.

  python3 tools/qqc-embed.py           # report what would change
  python3 tools/qqc-embed.py --apply   # write it

Run it after ANY change to the calculator in index.html. check-site.py fails
if the embed or a starter differs from what this writes. To put the starter on
another page, paste START and END where it goes, take any other id="booking"
off that page, and run this with --apply.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "tools" / "qqc-embed"
OUT = ROOT / "qqc-embed" / "index.html"
START = "<!-- quote-starter: written by tools/qqc-embed.py from tools/qqc-embed/starter.html. Edit that and rerun; don't edit here. -->"
END = "<!-- /quote-starter -->"
BLOCK = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
SKIP_DIRS = {"mockups", "systems", "_disabled", "social", "print", "tools", "drafts",
             "outreach", "reports", "node_modules"}


def between(s, a, b, what):
    """From a through b, a appearing exactly once, or stop: a homepage edit
    that moves these must be looked at, not guessed around."""
    if s.count(a) != 1:
        raise SystemExit(f"qqc-embed: expected one {what} in index.html, found {s.count(a)}")
    i = s.index(a)
    return s[i:s.index(b, i) + len(b)]


def embed():
    s = (ROOT / "index.html").read_text(encoding="utf-8")
    symbols = re.findall(r'<symbol id="(sv-[\w-]+)".*?</symbol>', s, re.S)
    sprite = "\n".join(m.group(0) for m in re.finditer(r'<symbol id="sv-[\w-]+".*?</symbol>', s, re.S))
    card = between(s, "<style>\n#qqcCard {", "</div><!-- /qqc-card-col -->", "calculator stylesheet")
    card = card[:-len("</div><!-- /qqc-card-col -->")].rstrip()
    for need in ('id="qqcCard"', "window.MikeyQQC", 'id="step8"'):
        if need not in card:
            raise SystemExit(f"qqc-embed: {need} is no longer inside the calculator block")
    lost = set(re.findall(r'href="#(sv-[\w-]+)"', card)) - set(symbols)
    if lost:
        raise SystemExit(f"qqc-embed: icons missing from the homepage sprite: {sorted(lost)}")
    out = (TPL / "embed.html").read_text(encoding="utf-8")
    for k, v in (("{{TOKENS}}", between(s, ":root {\n  /* Primary brand red", "\n}", "token block")),
                 ("{{SPRITE}}", between(s, "<style>svg.ic{", "</style>", "icon style") + '\n<svg aria-hidden="true" style="display:none">\n' + sprite + "\n</svg>"),
                 ("{{CARD}}", card)):
        out = out.replace(k, v)
    return out


def starter():
    s = (ROOT / "index.html").read_text(encoding="utf-8")
    def icon(m):
        g = re.search(r'<symbol id="' + m.group(1) + r'"[^>]*>(.*?)</symbol>', s, re.S)
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{g.group(1)}</svg>'
    body = re.sub(r"\{\{(sv-[\w-]+)\}\}", icon, (TPL / "starter.html").read_text(encoding="utf-8"))
    return START + "\n" + body.rstrip("\n") + "\n" + END


def wanted():
    """{path: text it should hold} for the embed and every page with a starter."""
    out, block = {OUT: embed()}, starter()
    for p in sorted(ROOT.rglob("*.html")):
        if p.relative_to(ROOT).parts[0] in SKIP_DIRS or p == OUT:
            continue
        src = p.read_text(encoding="utf-8")
        if START in src:
            out[p] = BLOCK.sub(lambda m: block, src)
    return out


def main():
    apply, n = "--apply" in sys.argv, 0
    for p, want in wanted().items():
        if p.exists() and p.read_text(encoding="utf-8") == want:
            continue
        n += 1
        print(("wrote " if apply else "would change ") + str(p.relative_to(ROOT)))
        if apply:
            p.parent.mkdir(exist_ok=True)
            p.write_text(want, encoding="utf-8")
    print(f"{n} file(s) {'changed' if apply else 'to change'}")


if __name__ == "__main__":
    main()
