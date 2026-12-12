#!/usr/bin/env python3
"""Keep internal links relative, so the site works at any address.

Root-relative links such as href="/style.css" only work when the site is
served at the root of a domain (thecommonswire.com). Relative links also work
at https://hkikramul.github.io/the-commons-wire/, inside an archived ZIP
(Zenodo, Software Heritage) and from a local folder. See PRESERVATION.md.

  python3 scripts/portable_links.py          # rewrite every page
  python3 scripts/portable_links.py --check  # list root-relative links, exit 1 if any
"""
import os, posixpath, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATTR = re.compile(r'((?:href|src|action|poster)=["\']|url=|location\.replace\(["\'])(/(?!/)[^"\')\s]*)')

def rel(page, target):
    base = posixpath.dirname(page)
    path, sep, rest = target.partition("?") if "?" in target.split("#")[0] else target.partition("#")
    if path.endswith("/") or path == "":
        out = posixpath.relpath(path.lstrip("/") or ".", base or ".") + "/"
        out = "./" if out == "./" or out == "./." else out
        if out.startswith("./") and len(out) > 2:
            out = out[2:]
    else:
        out = posixpath.relpath(path.lstrip("/"), base or ".")
    return out + (sep + rest if sep else "")

def pages():
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for f in files:
            if f.endswith((".html", ".css")):
                yield posixpath.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/")

def main():
    check = "--check" in sys.argv
    found = 0
    for page in sorted(pages()):
        p = os.path.join(ROOT, page)
        text = open(p, encoding="utf-8").read()
        hits = ATTR.findall(text)
        if not hits:
            continue
        found += len(hits)
        if check:
            for _, t in hits:
                print(f"{page}: {t}")
            continue
        new = ATTR.sub(lambda m: m.group(1) + rel(page, m.group(2)), text)
        open(p, "w", encoding="utf-8").write(new)
    if check:
        print(f"{found} root-relative link(s)" if found else "OK: all internal links are relative")
        sys.exit(1 if found else 0)
    print(f"rewrote {found} link(s)")

if __name__ == "__main__":
    main()
