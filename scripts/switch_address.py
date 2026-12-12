#!/usr/bin/env python3
"""Move the site to a new web address, for example when the domain lapses.

  python3 scripts/switch_address.py https://hkikramul.github.io/the-commons-wire

Replaces every https://thecommonswire.com link (canonical URLs, sitemap,
feed, structured data, scripts) with the new address and deletes CNAME.
Internal links are already relative, so pages, styles and images keep working.
Commit the result; then in GitHub → Settings → Pages, clear "Custom domain".
See PRESERVATION.md.
"""
import sys
from pathlib import Path

OLD = "https://thecommonswire.com"
ROOT = Path(__file__).resolve().parents[1]
EXT = {".html", ".xml", ".txt", ".py", ".json", ".md", ".cff", ".css", ".js", ".yml"}

def main():
    if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
        sys.exit(__doc__)
    new = sys.argv[1].rstrip("/")
    changed = 0
    for p in ROOT.rglob("*"):
        if ".git" in p.parts or not p.is_file() or p.suffix not in EXT:
            continue
        if p.name in {"PRESERVATION.md", "switch_address.py"}:
            continue
        s = p.read_text(encoding="utf-8")
        if OLD in s:
            p.write_text(s.replace(OLD, new), encoding="utf-8")
            changed += 1
    cname = ROOT / "CNAME"
    if cname.exists():
        cname.unlink()
        print("deleted CNAME")
    print(f"updated {changed} file(s) to {new}")

if __name__ == "__main__":
    main()
