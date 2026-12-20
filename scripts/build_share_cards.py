#!/usr/bin/env python3
"""Build social share cards (1200x630 PNG) and link-card meta tags for every page.

Run from the repository root after publishing or retitling a page, then run
scripts/build_seo.py:
    python3 scripts/build_share_cards.py            # only new or retitled pages
    python3 scripts/build_share_cards.py --force    # rebuild every card

Each card is a typographic card: the page's label, its headline and the wordmark,
set in the site's own fonts. It is not a photograph and carries no generated imagery.
Cards are written to assets/share/ and each page gets og:image, og:image:width,
og:image:height, og:image:alt and twitter:card="summary_large_image" in its <head>.

Needs Python Playwright and a Chrome or Chromium binary (set CHROME=/path/to/chrome
if it is not at /usr/bin/google-chrome). Redirect pages are skipped.
"""
import functools, hashlib, html, http.server, json, os, re, sys, threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://thecommonswire.com"
OUT = ROOT / "assets" / "share"
MANIFEST = OUT / "manifest.json"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
SKIP_DIRS = {".git", "docs", "scripts", "assets"}

TEMPLATE = """<!doctype html><html lang="{lang}" data-site="cw"><head><meta charset="utf-8">
<link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/assets/design/newsroom.css"><style>
html,body{{margin:0!important;background:#ffffff!important;color:#1a1a1a!important;width:1200px;height:630px;overflow:hidden}}
body{{background:#ffffff;color:#1a1a1a;display:flex;flex-direction:column;justify-content:space-between}}
.top{{padding:56px 72px 0;display:flex;justify-content:space-between;align-items:flex-start;gap:40px}}
.mark{{font:800 44px/1 var(--w-serif);letter-spacing:-.02em;border-bottom:6px solid #a0391f;padding-bottom:6px}}
.label{{font:800 22px/1.3 var(--w-sans);color:#0e4a4e;letter-spacing:{ls};text-transform:{tt};text-align:right;max-width:520px}}
h1{{margin:0;padding:0 72px;font:700 {size}px/{lh} var(--w-serif);letter-spacing:{hls};display:-webkit-box;-webkit-line-clamp:{clamp};-webkit-box-orient:vertical;overflow:hidden}}
.foot{{background:#f4f4f2;color:#1a1a1a;border-top:1px solid #e2e2df;padding:22px 72px;display:flex;justify-content:space-between;font:650 22px var(--w-sans)}}
.foot span:last-child{{color:#0e4a4e}}
</style></head><body>
<div class="top"><div class="mark">The Commons Wire</div><div class="label">{label}</div></div>
<h1>{title}</h1>
<div class="foot"><span>{tagline}</span><span>thecommonswire.com</span></div>
</body></html>"""


def text(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment or "")).strip()


def page_info(path):
    s = path.read_text(encoding="utf-8")
    if re.search(r'http-equiv="refresh"', s, re.I) or "<head" not in s:
        return None
    rel = path.relative_to(ROOT).as_posix()
    lang = (re.search(r'<html lang="([a-z-]+)"', s) or [None, "en"])[1]
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    og = re.search(r'<meta property="og:title" content="([^"]*)"', s)
    title = text(h1.group(1)) if h1 and "visually-hidden" not in h1.group(0) else text(og.group(1) if og else "")
    if not title:
        title = text((re.search(r"<title>(.*?)</title>", s, re.S) or [None, ""])[1]).split(" | ")[0]
    kicker = re.search(r'<p class="article-kicker">(.*?)</p>', s, re.S)
    if kicker:
        label = text(kicker.group(1))
    elif rel == "index.html":
        label = "Reporting · Analysis · Editorial"
    else:
        label = "বাংলা সংস্করণ" if lang == "bn" else ""
    return dict(path=path, rel=rel, src=s, lang=lang, title=title, label=label)


def card_name(rel):
    return "home.png" if rel == "index.html" else rel[:-5].replace("/", "--") + ".png"


def render(pages):
    from playwright.sync_api import sync_playwright
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    tmp = ROOT / "_share_card_tmp.html"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
            page = browser.new_page(viewport={"width": 1200, "height": 630})
            for i, info in enumerate(pages):
                bn = info["lang"] == "bn"
                n = len(info["title"])
                size = 76 if n < 45 else 64 if n < 75 else 54 if n < 110 else 46
                tagline = ("বাংলাদেশের শ্রমজীবী মানুষের জন্য তৃণমূলের সংবাদ" if bn
                           else "Grassroots news for Bangladesh’s working people")
                tmp.write_text(TEMPLATE.format(
                    lang=info["lang"], label=html.escape(info["label"]), title=html.escape(info["title"]),
                    tagline=tagline, size=size, lh="1.42" if bn else "1.12", hls="0" if bn else "-.012em",
                    clamp=3 if bn else 4, ls="0" if bn else ".03em", tt="none"),
                    encoding="utf-8")
                page.goto("http://127.0.0.1:%d/_share_card_tmp.html?n=%d" % (srv.server_address[1], i))
                page.evaluate("document.fonts.ready")
                page.wait_for_timeout(150)
                page.screenshot(path=str(OUT / card_name(info["rel"])))
                print("card:", card_name(info["rel"]))
            browser.close()
    finally:
        tmp.unlink(missing_ok=True)
        srv.shutdown()


def inject(info):
    url = ORIGIN + "/assets/share/" + card_name(info["rel"])
    alt = html.escape(("The Commons Wire: " + info["title"]) if info["rel"] != "index.html" else
                      "The Commons Wire: grassroots news for Bangladesh’s working people", quote=True)
    # Drop build_seo.py's managed block; it is rebuilt next and then keeps this og:image
    s = re.sub(r"\s*<!-- seo:social -->.*?<!-- /seo:social -->", "", info["src"], flags=re.S)
    s = re.sub(r'\s*<meta (?:property|name)="(?:og:image(?::[a-z]+)?|twitter:card|twitter:image)" content="[^"]*">', "", s)
    tags = ('<meta property="og:image" content="%s">\n<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="%s">\n'
            '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="%s">' % (url, alt, url))
    anchor = re.search(r'<meta property="og:url"[^>]*>', s) or re.search(r'<link rel="canonical"[^>]*>', s)
    s = s[:anchor.end()] + "\n" + tags + s[anchor.end():] if anchor else s.replace("</head>", tags + "\n</head>", 1)
    if s != info["src"]:
        info["path"].write_text(s, encoding="utf-8")


def main():
    force = "--force" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    files = [f for f in sorted(ROOT.rglob("*.html"))
             if not (set(f.relative_to(ROOT).parts) & SKIP_DIRS) and not f.name.startswith(("google", "_share"))]
    pages = [p for p in map(page_info, files) if p]
    todo = []
    for p in pages:
        key = hashlib.sha1((p["lang"] + p["label"] + p["title"]).encode()).hexdigest()[:12]
        if force or manifest.get(p["rel"]) != key or not (OUT / card_name(p["rel"])).exists():
            todo.append(p)
        manifest[p["rel"]] = key
    if todo:
        render(todo)
    for p in pages:
        inject(p)
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    print("%d pages, %d cards rendered" % (len(pages), len(todo)))


if __name__ == "__main__":
    main()
