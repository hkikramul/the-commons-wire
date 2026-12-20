#!/usr/bin/env python3
"""Attach the newsroom design layer to every page of The Commons Wire.

Idempotent. For every HTML page that is not a forwarding page it marks <html>
with data-site="cw" and links assets/design/newsroom.css (relative path, so the
site stays portable) as the last stylesheet in <head>. Content is never touched.
Run after publishing a page:  python3 scripts/apply_design_system.py
"""
import os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "20261220"
LINK_RE = re.compile(r'<link rel="stylesheet" href="[./]*assets/design/newsroom\.css[^"]*">')


def apply(path: pathlib.Path) -> bool:
    html = path.read_text(encoding="utf-8")
    if re.search(r'http-equiv=["\']refresh', html, re.I) or "</head>" not in html:
        return False
    original = html
    rel = os.path.relpath(ROOT / "assets/design/newsroom.css", path.parent).replace(os.sep, "/")
    html = LINK_RE.sub("", html)
    html = html.replace("</head>", f'<link rel="stylesheet" href="{rel}?v={VERSION}"></head>', 1)
    m = re.search(r"<html\b[^>]*>", html, re.I)
    if m and "data-site=" not in m.group(0):
        html = html[: m.start()] + m.group(0)[:-1] + ' data-site="cw">' + html[m.end():]
    if html != original:
        path.write_text(html, encoding="utf-8")
        return True
    return False


def main() -> int:
    changed = sum(apply(p) for p in sorted(ROOT.rglob("*.html")) if ".git" not in p.parts)
    print(f"design layer applied to {changed} page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
