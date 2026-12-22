# Junbi — landing page, privacy policy and support

The site of the iPhone, iPad and Mac game *Junbi: Olympic Taekwondo* (Notemia): https://notemia.app/junbi/
It is served from the folder `junbi/` of the `notemia/app` repository; the sources and the builder are here. (The pages of this repository only redirect there.)

- **Landing page**, 18 languages of the game (en-GB is served by the English page): `_src/landing/`
  - `copy_.py` the texts; `game.json` names, places, belts and techniques from the game's own tables (`python3 _src/landing/pull_game.py <checkout of the game>`)
  - `page.py` the page and its SEO (hreflang, structured data, share card); `style.css`, `replay.js` (both go inside the page)
  - `media/` pictures and the hero replay, cut from `~/Documents/Junbi-promo` by `python3 _src/landing/media.py`; `qr.svg` the App Store code; `fonts/` sources (SIL OFL), cut to the letters of each page while building
  - `SOON` in `page.py`: languages that the released game does not have yet (ja, vi, th, id, it). Their pages say so. **Empty it when that version is in the App Store.**
- **Privacy policy and support**, 12 languages: `_src/langs.py`, `extra.py`, `stats.py`. The pages of ja, vi, th, id and it link to the English ones.

Build into a clone of `notemia/app` (needs Python with `fonttools` and `brotli`):

    JUNBI_OUT=<clone of notemia/app>/junbi python3 _src/build.py

Then move the `<url>` lines of the built `junbi/sitemap.xml` into the common `sitemap.xml` in the root of that repository, delete `junbi/.nojekyll`, `junbi/robots.txt` and `junbi/sitemap.xml`, commit and push: GitHub Pages publishes `main`.
Contact address and the Unity privacy-policy link are in `_src/build.py`.
