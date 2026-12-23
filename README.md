# Junbi — landing page, privacy policy and support

The site of the iPhone, iPad and Mac game *Junbi: Olympic Taekwondo* (Notemia): https://notemia.app/junbi/
It is served from the folder `junbi/` of the `notemia/app` repository; the sources and the builder are here. (The pages of this repository only redirect there.)

- **Landing page**, 18 languages of the game (en-GB is served by the English page): `_src/landing/`
  - `copy_.py` the texts; `game.json` names, places, belts and techniques from the game's own tables (`python3 _src/landing/pull_game.py <checkout of the game>`)
  - `page.py` the page and its SEO (hreflang, structured data, share card); `style.css`, `replay.js` (both go inside the page)
  - `media/` pictures and the hero replay, cut from `~/Documents/Junbi-promo` by `python3 _src/landing/media.py`; `qr.svg` the App Store code; `fonts/` sources (SIL OFL), cut to the letters of each page while building
  - `SOON` in `page.py`: languages that the released game does not have yet (ja, vi, th, id, it). Their pages say so. **Empty it when that version is in the App Store.**
- **Privacy policy and support**, 17 languages (es-MX uses the Spanish pages): `_src/langs.py` with `extra.py` and `stats.py`; ja, vi, th, id and it are in `_src/langs_new.py`, already merged. When the policy changes, change both places.
- All landing texts and the five new policies were proofread on 2026-12-22 by AI editors, one per language group, not by people.
  The texts were made plainer on 2026-12-23 and proofread again the same way. `BIO` (one plain fact about each fighter), `O`, `X` and `SIG` in `copy_.py` replace the game's own short lines on the page; the game itself is not changed.

Build into a clone of `notemia/app` (needs Python with `fonttools` and `brotli`):

    JUNBI_OUT=<clone of notemia/app>/junbi python3 _src/build.py

Then move the `<url>` lines of the built `junbi/sitemap.xml` into the common `sitemap.xml` in the root of that repository, delete `junbi/.nojekyll`, `junbi/robots.txt` and `junbi/sitemap.xml`, commit and push: GitHub Pages publishes `main`.
Contact address and the Unity privacy-policy link are in `_src/build.py`.
