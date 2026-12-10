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
    block = '<script type="application/ld+json" id="ld-article">' + json.dumps(data, ensure_ascii=False) + "</script>"
    s = re.sub(r'\s*<script type="application/ld\+json" id="ld-article">.*?</script>', "", p["src"], flags=re.S)
    s = s.replace("</head>", "  " + block + "\n</head>", 1)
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
