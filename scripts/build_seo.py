#!/usr/bin/env python3
"""Build sitemap.xml, feed.xml and robots.txt, and refresh NewsArticle structured data.

Run from the repository root after publishing or moving an article:
    python3 scripts/build_seo.py
Pages that redirect (meta refresh) are left out. Article pages get one
<script type="application/ld+json" id="ld-article"> block, rebuilt each run.
"""
import json, re
from pathlib import Path
from datetime import datetime, timezone
from email.utils import format_datetime
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://thecommonswire.com"
SECTIONS = {"analysis", "editorial", "reporting", "opinion", "satire", "fact-check", "factcheck"}
ORG = {"@type": "NewsMediaOrganization", "name": "The Commons Wire", "url": ORIGIN + "/"}

def meta(s, name):
    m = re.search(r'<meta (?:name|property)="%s" content="([^"]*)"' % re.escape(name), s)
    return m.group(1) if m else ""

def info(path):
    s = path.read_text(encoding="utf-8")
    if re.search(r'http-equiv="refresh"', s, re.I) or 'name="robots" content="noindex' in s:
        return None
    rel = path.relative_to(ROOT).as_posix()
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    url = canon.group(1) if canon else ORIGIN + "/" + rel.replace("index.html", "")
    title = re.sub(r"\s*\|\s*The Commons Wire\s*$", "", (re.search(r"<title>(.*?)</title>", s, re.S) or [None, ""])[1]).strip()
    lang = (re.search(r'<html lang="([a-z-]+)"', s) or [None, "en"])[1]
    t = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})', s)
    parts = rel.split("/")
    sec = parts[1] if parts[0] == "bn" and len(parts) > 2 else parts[0]
    return dict(path=path, rel=rel, src=s, url=url, title=title, desc=meta(s, "description"),
                lang=lang, date=t.group(1) if t else "", article=sec in SECTIONS and len(parts) > 1, section=sec)


DEFAULT_IMAGE = ORIGIN + "/assets/share-card.jpg"

def share_image(p):
    """The page's own og:image if an editor set one, else the site share card.
    Body photos are not picked automatically: an editor chooses the lead image."""
    src = re.sub(r'<!-- seo:social -->.*?<!-- /seo:social -->', "", p["src"], flags=re.S)
    own = re.search(r'<meta property="og:image" content="([^"]+)"', src)
    return own.group(1) if own else DEFAULT_IMAGE

def social_tags(s, p, data):
    """Open Graph, Twitter card, x-default hreflang and RSS link, in one managed block rebuilt each run.
    A tag the page already sets by hand is left alone and not repeated."""
    s = re.sub(r'\s*<!-- seo:social -->.*?<!-- /seo:social -->', "", s, flags=re.S)
    tags = []
    def need(pattern):
        return not re.search(pattern, s)
    if need(r'property="og:image"'):
        tags.append('<meta property="og:image" content="%s">' % escape(data["image"][0], {'"': "&quot;"}))
        if data["image"][0] == DEFAULT_IMAGE:
            tags.append('<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">')
            tags.append('<meta property="og:image:alt" content="The Commons Wire">')
    if need(r'property="og:site_name"'):
        tags.append('<meta property="og:site_name" content="The Commons Wire">')
    if need(r'property="og:locale"'):
        tags.append('<meta property="og:locale" content="%s">' % ("bn_BD" if p["lang"] == "bn" else "en_GB"))
    if p["date"] and need(r'property="article:published_time"'):
        tags.append('<meta property="article:published_time" content="%s">' % p["date"])
    if need(r'name="twitter:card"'):
        tags.append('<meta name="twitter:card" content="summary_large_image">')
    alts = dict(re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="([^"]+)"', s))
    if alts and "x-default" not in alts:
        tags.append('<link rel="alternate" hreflang="x-default" href="%s">' % alts.get("en", p["url"]))
    if need(r'application/rss\+xml'):
        tags.append('<link rel="alternate" type="application/rss+xml" title="The Commons Wire" href="%s/feed.xml">' % ORIGIN)
    if not tags:
        return s
    block = "<!-- seo:social -->" + "".join(tags) + "<!-- /seo:social -->"
    return s.replace("</head>", "  " + block + "\n</head>", 1)

def footer_standards_link(s, p):
    """Point every article to the corrections policy (published, dated corrections are a newsroom norm)."""
    if 'class="standards-link"' in s or '<footer class="article-footer">' not in s:
        return s
    up = "../" * (p["rel"].count("/"))
    label = "সংশোধন ও সম্পাদকীয় নীতি" if p["lang"] == "bn" else "Corrections and editorial policy"
    link = '<a class="standards-link" href="%seditorial-policy.html#corrections">%s</a>' % (up, label)
    return re.sub(r'(<footer class="article-footer">.*?)(</footer>)', lambda m: m.group(1) + link + m.group(2), s, count=1, flags=re.S)

pages = [p for p in (info(f) for f in sorted(ROOT.rglob("*.html"))
         if not any(x in f.parts for x in (".git", "docs", "scripts"))) if p]

# NewsArticle structured data
for p in pages:
    if not p["article"]:
        continue
    data = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": p["title"][:110],
            "description": p["desc"], "inLanguage": p["lang"], "url": p["url"],
            "mainEntityOfPage": p["url"], "isAccessibleForFree": True,
            "articleSection": p["section"].replace("-", " ").title(),
            "publisher": ORG, "author": ORG}
    by = re.search(r'>By (?:<a[^>]*>)?([^<]{3,80})<', p["src"])
    if by:
        data["author"] = {"@type": "Person", "name": by.group(1).strip()}
    if p["date"]:
        data["datePublished"] = p["date"]
        upd = re.search(r'<time[^>]*class="[^"]*updated[^"]*"[^>]*datetime="(\d{4}-\d{2}-\d{2})', p["src"])
        data["dateModified"] = upd.group(1) if upd else p["date"]
    data["image"] = [share_image(p)]
    block = '<script type="application/ld+json" id="ld-article">' + json.dumps(data, ensure_ascii=False) + "</script>"
    s = re.sub(r'\s*<script type="application/ld\+json" id="ld-article">.*?</script>', "", p["src"], flags=re.S)
    s = s.replace("</head>", "  " + block + "\n</head>", 1)
    s = social_tags(s, p, data)
    s = footer_standards_link(s, p)
    if s != p["src"]:
        p["path"].write_text(s, encoding="utf-8")

# sitemap
lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in pages:
    lines.append("  <url><loc>%s</loc>%s</url>" % (escape(p["url"]), "<lastmod>%s</lastmod>" % p["date"] if p["date"] else ""))
lines.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

# RSS feed, newest first
arts = sorted([p for p in pages if p["article"]], key=lambda p: p["date"], reverse=True)
items = []
for p in arts[:50]:
    d = datetime.fromisoformat(p["date"]).replace(tzinfo=timezone.utc) if p["date"] else None
    items.append("<item><title>%s</title><link>%s</link><guid>%s</guid><description>%s</description>%s</item>" % (
        escape(p["title"]), escape(p["url"]), escape(p["url"]), escape(p["desc"]),
        "<pubDate>%s</pubDate>" % format_datetime(d) if d else ""))
feed = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>The Commons Wire</title>'
        "<link>%s/</link><description>Working-class news from the ground up.</description><language>en</language>%s</channel></rss>\n" % (ORIGIN, "".join(items)))
(ROOT / "feed.xml").write_text(feed, encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % ORIGIN, encoding="utf-8")
print(f"{len(pages)} pages in sitemap, {len(arts)} articles in feed")
