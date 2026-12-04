#!/usr/bin/env python3
"""Inventory English editorial pages and useful completeness signals."""
import csv, sys
from pathlib import Path
from html.parser import HTMLParser

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.lang = ""
        self.visual = False
        self.image_alt_missing = 0
        self.source_links = 0
        self.article = False
        self.feed(path.read_text(encoding="utf-8", errors="replace"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang", "")
        if tag == "article" or (tag == "main" and set(a.get("class","").split()) & {"article-body","article-page","reading"}): self.article = True
        if tag == "figure" and a.get("data-editorial-visual"): self.visual = True
        if tag == "img" and not a.get("alt"): self.image_alt_missing += 1
        if tag == "a" and a.get("href","").startswith("https://"): self.source_links += 1

scopes = sys.argv[1].split(",")
writer=csv.writer(sys.stdout)
writer.writerow(["path","language","marked_visual","external_links","images_missing_alt","classification"])
for scope in scopes:
    for p in sorted(Path(scope).rglob("*.html")):
        if p.parts[0] in {"docs","assets","scripts",".github"} or p.name in {"index.html","404.html"}: continue
        page=Page(p)
        writer.writerow([p.as_posix(),page.lang,page.visual,page.source_links,page.image_alt_missing,"article candidate" if page.article else "manual classification required"])
