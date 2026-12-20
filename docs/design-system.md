# Newsroom design layer (December 2026)

`assets/design/newsroom.css` is the last stylesheet on every page (`<html data-site="cw">`). It sets typography, colour, spacing, navigation, the front-page story grid and dark mode on top of `style.css` and `article.css`, without changing content, visuals or scripts.

- New page: run `python3 scripts/apply_design_system.py` (idempotent, relative links, skips forwarding pages), then `python3 scripts/build_seo.py` as usual.
- Typefaces (SIL OFL, self-hosted): Source Serif 4 for headlines and English body, Source Sans 3 for labels and navigation, Noto Sans/Serif Bengali for Bangla.
- Identity: near-white paper, black headline ink, a clay-red label colour for content banners (Reporting, Analysis, Editorial...), deep river teal for links.
- Front page: the newest story leads at full width, the rest follow in a two-column ruled grid; the mission statement follows the news.
- Dark mode follows the reader's system setting; charts keep a light panel so their colours stay as published.
