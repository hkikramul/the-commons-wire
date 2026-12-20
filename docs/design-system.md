# Newsroom design layer (December 2026)

`assets/design/newsroom.css` is the last stylesheet on every page (`<html data-site="cw">`). It sets typography, colour, spacing, navigation, the front-page story grid and dark mode on top of `style.css` and `article.css`, without changing content, visuals or scripts.

- New page: run `python3 scripts/apply_design_system.py` (idempotent, relative links, skips forwarding pages), then `python3 scripts/build_seo.py` as usual.
- Typefaces (SIL OFL, self-hosted): Source Serif 4 for headlines and English body, Source Sans 3 for labels and navigation, Noto Sans/Serif Bengali for Bangla.
- Identity: near-white paper, black headline ink, a clay-red label colour for content banners (Reporting, Analysis, Editorial...), deep river teal for links.
- Front page: the newest story leads at full width, the rest follow in a two-column ruled grid; the mission statement follows the news.
- Dark mode follows the reader's system setting; charts keep a light panel so their colours stay as published.

## Calm reading revision (December 2026)
- White pages and neutral near-black text; colour is kept for links and category labels.
- Dark hero banners render as light panels. Dark mode uses neutral greys; chart panels stay light.
- A Playwright contrast audit over every page found no text below 3:1 in light or dark mode after this pass (two remaining reports are tool false positives on CSS color() values that are in fact dark text on white).

## International newspaper theme (December 2026)
- Layout follows the conventions of major English-language newspapers: a deep-navy masthead band (#0f2240) with a large white serif wordmark, a darker navigation bar, coloured section kickers, a highlighted lead story and a ruled grid. Own colours and type; no other newspaper's branding.
