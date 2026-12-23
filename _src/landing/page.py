"""The landing page (home page of every language): one static file with its style and script inside, pictures and fonts in a/.
Copy: copy_.py; the game's own words: game.json (pull_game.py); pictures: media/ (media.py). Called by _src/build.py."""
import hashlib, html, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from copy_ import C, O, BIO, X, SIG
G = json.load(open(HERE + '/game.json', encoding='utf-8'))
APP = '6835348640'; STORE = f'https://apps.apple.com/app/id{APP}'
# folder of the language, hreflang, its own name, the folder of its privacy and support pages (es-MX: the Spanish ones)
LANGS = [('en', '', 'en', 'English', ''), ('ru', 'ru/', 'ru', 'Русский', 'ru/'), ('fr', 'fr/', 'fr', 'Français', 'fr/'), ('de', 'de/', 'de', 'Deutsch', 'de/'), ('es', 'es/', 'es', 'Español', 'es/'),
         ('es-mx', 'es-mx/', 'es-MX', 'Español (México)', 'es/'), ('pt-br', 'pt-br/', 'pt-BR', 'Português (Brasil)', 'pt-br/'), ('it', 'it/', 'it', 'Italiano', 'it/'), ('pl', 'pl/', 'pl', 'Polski', 'pl/'), ('tr', 'tr/', 'tr', 'Türkçe', 'tr/'),
         ('ar', 'ar/', 'ar', 'العربية', 'ar/'), ('ko', 'ko/', 'ko', '한국어', 'ko/'), ('ja', 'ja/', 'ja', '日本語', 'ja/'), ('zh-hans', 'zh-hans/', 'zh-Hans', '简体中文', 'zh-hans/'), ('zh-hant', 'zh-hant/', 'zh-Hant', '繁體中文', 'zh-hant/'),
         ('vi', 'vi/', 'vi', 'Tiếng Việt', 'vi/'), ('th', 'th/', 'th', 'ไทย', 'th/'), ('id', 'id/', 'id', 'Bahasa Indonesia', 'id/')]
# languages of the page that the game in the App Store does not have yet: they show the line "comes with the next update". Empty this when that version is out.
SOON = {'ja', 'vi', 'th', 'id', 'it'}
ORDER = ['marcus', 'yuna', 'kerem', 'lucia', 'tommy', 'astrid', 'rafael', 'amara', 'gleb', 'valeria']      # Marcus first: he is the free fighter
BELTS = [('white', '#fbfcfe', '#0a0d14', '46%', '66%'), ('yellow', '#f3c22b', '#0a0d14', '50%', '73%'), ('green', '#157a45', '#fff', '54%', '73%'), ('blue', '#1c4fb8', '#fff', '58%', '84%'), ('red', '#c31f27', '#fff', '62%', '92%'), ('black', '#0c0e13', '#fff', '100%', '100%')]
PLACES = [('hanok', 25), ('jeju', 66), ('paris', 20), ('istanbul', 66), ('beijing', 58), ('chichen', 72)]      # x: where the kick is in the picture, for the narrow slabs
# long words of the heading: its size next to the lapel (on a wide screen)
# the hero replay: frames of media/hero.mp4 (60 a second), written by media.py; the contact, the still picture, the last one, the points
HERO = json.load(open(HERE + '/media/hero.json'))
PHONE = '(max-width:820px),(max-aspect-ratio:1/1)'; WIDE = '(min-width:820.02px) and (min-aspect-ratio:1001/1000)'      # the two layouts, as in style.css and replay.js
HS = {'it': .74, 'pt-br': .86, 'ja': .8, 'id': .82, 'ru': .92, 'de': .77, 'vi': .73, 'fr': .84, 'es': .82, 'es-mx': .81, 'th': .86, 'pl': .88}
SYS = {'ar': '"Geeza Pro","SF Arabic","Segoe UI","Noto Naskh Arabic",Tahoma,sans-serif', 'ko': '"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif', 'ja': '"Hiragino Sans","Yu Gothic","Noto Sans JP",sans-serif',
       'zh-hans': '"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif', 'zh-hant': '"PingFang TC","Microsoft JhengHei","Noto Sans TC",sans-serif'}
FALL = '-apple-system,"Segoe UI",Roboto,Arial,sans-serif'
e = lambda s: html.escape(s, quote=False); q = lambda s: html.escape(s, quote=True)
br = lambda s: e(s) if '|' not in s else ''.join(f'<span class="nb">{e(x)}</span>' for x in s.split('|'))

def subset(src, text, out, wght=None):
    """Only the letters this page uses: 8-20 KB instead of 170-470. Needs fonttools and brotli."""
    from fontTools import subset as S
    from fontTools.ttLib import TTFont
    f = TTFont(f'{HERE}/fonts/{src}')
    if wght and 'fvar' in f:
        from fontTools.varLib.instancer import instantiateVariableFont
        f = instantiateVariableFont(f, {'wght': wght})
    o = S.Options(); o.flavor = 'woff2'; o.layout_features = ['*'] if out.split('/')[-1].startswith('th-') else ['kern', 'mark', 'mkmk', 'ccmp', 'liga', 'locl', 'tnum']; o.hinting = False; o.name_IDs = [0, 1, 2, 13, 14]      # Thai: sara am is taken apart by the font (U+0E4D)
    s = S.Subsetter(o); s.populate(text=text); s.subset(f); f.flavor = 'woff2'; f.save(out)
def fonts(code, text, dst):
    """Writes the language's fonts and returns (css, address of the one to preload)."""
    ascii_ = ''.join(map(chr, range(32, 127))); chars = ''.join(sorted(set(text) | set(text.upper()) | set(ascii_) | set('İıß’“”«»„–—·×°\u0e4d'))); css = []
    def add(fam, src, name, use, w, wght=None, urange=''):
        p = f'{dst}/a/{name}.woff2'; subset(src, use, p, wght); v = hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
        css.append(f'@font-face{{font-family:{fam};src:url(@a/{name}.woff2?v={v}) format("woff2");font-weight:{w};font-display:swap{urange}}}'); return f'a/{name}.woff2?v={v}'
    if code in SYS: first = add('Mark', 'Oswald.ttf', 'mark', ascii_, 700, 700); head = body = SYS[code]; hw = 700
    elif code == 'th':
        first = add('Head', 'Kanit-Medium.ttf', 'th-h', chars, 600); add('Mark', 'Oswald.ttf', 'mark', ascii_, 700, 700); add('Body', 'Sarabun-Regular.ttf', 'th-r', chars, 400); add('Body', 'Sarabun-Bold.ttf', 'th-b', chars, 700)
        head, body, hw = f'Head,{FALL}', f'Body,{FALL}', 600
    else:
        b = 'Sarabun' if code == 'vi' else 'PTSans'; first = add('Mark', 'Oswald.ttf', code + '-h', chars, '600 700', None); add('Body', b + '-Regular.ttf', code + '-r', chars, 400); add('Body', b + '-Bold.ttf', code + '-b', chars, 700)
        head, body, hw = f'Mark,"Arial Narrow",{FALL}', f'Body,{FALL}', 600
    css.append(f':root{{--mark:Mark,"Arial Narrow",{FALL};--head:{head};--body:{body};--hw:{hw};--hangul:"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Noto Sans CJK KR",sans-serif}}')
    return ''.join(css), first

def pic(up, name, w, h, alt, lazy=True, sizes=''):
    v = ver(name); return (f'<picture><source type="image/avif" srcset="{up}a/{name}.avif?v={v}"><img src="{up}a/{name}.webp?v={v}" width="{w}" height="{h}" alt="{q(alt)}"' + (' loading="lazy" decoding="async"' if lazy else '') + '></picture>')
_v = {}
def ver(name, ext='avif'):
    k = f'{name}.{ext}'
    if k not in _v: _v[k] = hashlib.md5(open(f'{HERE}/media/{k}', 'rb').read()).hexdigest()[:8]
    return _v[k]

def body(code, folder, labels, mail):
    c, g = C[code], {**G[code], **X.get(code, {})}; up = '../' * folder.count('/'); fs = {f['id']: {**f, 'bio': BIO[code, f['id']], 'sig': SIG.get(code, {}).get(f['id'], f['sig'])} for f in g['fighters']}; opens = {**g['opens'], **O.get(code, {})}; help_ = up + next(l[4] for l in LANGS if l[0] == code)
    opens.update(white=c['white'], green=c['green']); h = []; w = h.append
    v, vs = ver('hero'), ver('hero-s')
    w(f'<header class="hero hit"' + (f' style="--hs:{HS[code]}"' if code in HS else '') + '>' + f'<div class="pic"><picture><source media="{PHONE}" type="image/avif" srcset="{up}a/hero-s.avif?v={vs}"><source media="{PHONE}" srcset="{up}a/hero-s.webp?v={vs}"><source type="image/avif" srcset="{up}a/hero.avif?v={v}">'
      f'<img src="{up}a/hero.webp?v={v}" width="1920" height="1080" alt="{q(c["alt"])}" fetchpriority="high"></picture><video muted playsinline preload="none" tabindex="-1" aria-hidden="true" data-l="{up}a/hero.mp4?v={ver("hero", "mp4")}" data-s="{up}a/hero-s.mp4?v={ver("hero-s", "mp4")}"></video></div>')
    w('<div class="jacket weave"></div><svg class="lapel" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path fill="#0a0d14" d="M24 0h3.4l24 100H48z"/><line x1="24.6" y1="0" x2="48.6" y2="100"/><line x1="26.8" y1="0" x2="50.8" y2="100"/></svg>')
    w(f'<nav class="top"><a class="brand" href="{up}{folder}" aria-label="Junbi">JUNBI <i lang="ko" aria-hidden="true">준비</i></a><details class="lang"><summary>{e(c["lang"])}</summary><ul>')
    for lc, f, hl, nm, _ in LANGS: w(f'<li><a href="{up or "./"}{f}" hreflang="{hl}" lang="{hl}"{" aria-current=page" if lc == code else ""}>{nm}</a></li>')
    w('</ul></details></nav>')
    w(f'<p class="verdict" aria-hidden="true"><b dir="ltr">+{HERO["pts"]}</b><span>{e(c["verdict"])}</span></p>')
    w(f'<div class="board stitch"><p class="side chung"><span dir="auto">{e(fs["yuna"]["name"])}</span><b id="s">{HERO["pts"]}</b></p><div class="jog"><p dir="auto"><b>{e(c["replay"])}</b><span>{e(c["drag"])}</span></p><div class="track"><input type="range" min="0" max="{HERO["end"]}" value="{HERO["rest"]}" aria-label="{q(c["replay"] + ": " + c["drag"])}"></div></div><p class="side hong"><b>0</b><span dir="auto">{e(fs["tommy"]["name"])}</span></p></div>')
    w(f'<div class="say"><h1>{br(c["h1"])}</h1><p class="lead">{e(c["lead"])}</p><a class="cta" href="{STORE}">{e(c["cta"])}</a><p class="plat">{e(c["plat"])}</p>' + (f'<p class="soon">{e(c["soon"])}</p>' if code in SOON else '') + '</div></header><main>')
    # belts
    w(f'<section class="belts weave"><header><h2>{e(c["belts"])}</h2><p>{e(g["exam"])}</p></header><div class="exam">{pic(up, "exam", 720, 900, g["exam"])}</div><ol>')
    for b, col, t, wd, m in BELTS:
        w(f'<li><div class="belt" style="--c:{col};--t:{t};--w:{wd};--m:{m}' + (';--s:rgb(255 255 255/.1)' if b == 'black' else '') + f'"><h3>{e(g["belts"][b])}</h3><span>{e(opens[b])}</span>' + ('<i class="dan" aria-hidden="true"><i></i><i></i><i></i></i>' if b == 'black' else '') + '</div>'
          + (f'<em>{e(c["free"])}</em>' if b in ('white', 'yellow') else f'<em>{e(c["full"])}</em>' if b == 'green' else '') + '</li>')
    w(f'</ol><p class="buy">{e(g["buy"])}</p></section>')
    # places
    w(f'<section class="places"><h2>{e(g["arenas"])}</h2><ul class="row">')
    for k, x in PLACES: w(f'<li style="--x:{x}%">{pic(up, k, 720, 1000, g["places"][k] + " — Junbi")}<span>{e(re.split(r"[·,،，、]" + ("| " if code == "th" else ""), g["places"][k])[0].strip() if k != "hanok" else g["places"][k])}</span></li>')
    # fighters: ten radio buttons, no script
    w(f'</ul></section><section class="fighters"><h2>{e(g["ten"])}</h2><style>' + ''.join(f'#f-{i}:checked~.faces [for=f-{i}] img{{opacity:1}}#f-{i}:checked~.faces [for=f-{i}]::after{{transform:none}}#f-{i}:checked~.w-{i}{{display:grid}}#f-{i}:focus-visible~.faces [for=f-{i}]{{outline:3px solid var(--gold)}}' for i in ORDER) + '</style>')
    for i in ORDER: w(f'<input class="sr" type="radio" name="f" id="f-{i}"{" checked" if i == ORDER[0] else ""}>')
    w('<div class="faces">' + ''.join(f'<label for="f-{i}">{pic(up, "f-" + i, 256, 256, fs[i]["name"])}</label>' for i in ORDER) + '</div>')
    for i in ORDER:
        f = fs[i]; w(f'<article class="who w-{i}"><div><h3>{e(f["name"])}' + (f'<span class="tag">{e(c["free"])}</span>' if i == 'marcus' else '') + f'</h3><p>{e(f["country"])}</p><p class="bio">{e(f["bio"])}</p></div><div class="sig"><b>{e(g["sig"])}</b><strong lang="ko-Latn" dir="ltr">{e(f["ko"])}</strong><span>{e(f["sig"])}</span><p class="pts" role="img" aria-label="{f["pts"].replace(" ", " + ")}">' + ''.join(f'<i>{p}</i>' for p in f['pts'].split()) + '</p></div></article>')
    # questions, the call
    w(f'</section><section class="end weave"><div><h2>{e(c["faq"])}</h2>')
    for n, (a, b) in enumerate(c['qa']): w(f'<details{" open" if n == 0 else ""}><summary>{e(a)}</summary><p>{e(b)}</p></details>')
    qr = open(HERE + '/qr.svg', encoding='utf-8').read()
    w(f'</div><div class="call"><p class="big" lang="ko" aria-hidden="true">준비</p><h2>{br(c["junbi"])}</h2><p>{e(c["junbi_p"])}</p><a class="cta" href="{STORE}">{e(c["cta"])}</a><div class="scan">{qr}<p>{e(c["qr"])}</p></div></div></section></main>')
    w(f'<footer class="stitch"><p class="thread" aria-hidden="true"><span lang="ko">준비</span><b>JUNBI</b></p><a href="{help_ or "./"}privacy.html">{e(labels[0])}</a><a href="{help_ or "./"}support.html">{e(labels[1])}</a><a href="mailto:{mail}">{mail}</a><span>© 2026 Notemia</span></footer>')
    return ''.join(h)

def ld(code, url, base):
    c, g = C[code], G[code]; hl = next(l[2] for l in LANGS if l[0] == code)
    game = {'@type': ['VideoGame', 'MobileApplication'], '@id': base + '#game', 'name': 'Junbi: Olympic Taekwondo', 'alternateName': ['Junbi', '준비'], 'url': url, 'description': c['desc'], 'image': base + 'a/og.jpg', 'screenshot': [base + f'a/{k}.webp' for k in ('hero', 'hanok', 'exam')],
            'genre': ['Fighting game', 'Sports game', 'Martial arts'], 'applicationCategory': 'GameApplication', 'operatingSystem': 'iOS 15+, iPadOS 15+, macOS 12+', 'gamePlatform': ['iPhone', 'iPad', 'Mac'], 'playMode': ['SinglePlayer', 'MultiPlayer'],
            'inLanguage': [l[2] for l in LANGS if l[0] not in SOON] + ['en-GB'], 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD', 'url': STORE, 'availability': 'https://schema.org/InStock'}, 'installUrl': STORE, 'sameAs': [STORE], 'publisher': {'@type': 'Organization', 'name': 'Notemia', 'url': 'https://notemia.app/'}}
    faq = {'@type': 'FAQPage', 'inLanguage': hl, 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in c['qa']]}
    return json.dumps({'@context': 'https://schema.org', '@graph': [game, faq]}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def build(site, base, labels, mail, icon):
    """Every language's index.html and the folder a/. labels: {language: (privacy, support)} of the pages that exist."""
    os.makedirs(site + '/a', exist_ok=True)
    for f in os.listdir(HERE + '/media'):
        if f != 'hero.json': shutil.copy(f'{HERE}/media/{f}', f'{site}/a/{f}')
    mini = lambda s: re.sub(r'\s*\n\s*', '', re.sub(r'/\*.*?\*/', '', s, flags=re.S))
    frames = lambda f: mini(re.sub('@(HIT|REST|END|PTS)', lambda m: str(HERO[m[1].lower()]), open(f'{HERE}/{f}', encoding='utf-8').read()))      # @HIT and the others: media/hero.json
    css, js = frames('style.css'), frames('replay.js')
    for code, folder, hl, _, legal in LANGS:
        c = C[code]; up = '../' * folder.count('/'); url = base + folder; lb = labels[legal.strip('/') or 'en'] if legal or code == 'en' else labels['en']; b = body(code, folder, lb, mail)
        text = html.unescape(re.sub(r'<style>.*?</style>|<svg.*?</svg>|<[^>]+>', ' ', b)); fc, first = fonts(code, text, site)
        head = [f'<!doctype html><html lang="{hl}" dir="{"rtl" if code == "ar" else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(c["title"])}</title><meta name="description" content="{q(c["desc"])}">',
                f'<link rel="canonical" href="{url}">', *[f'<link rel="alternate" hreflang="{l[2]}" href="{base}{l[1]}">' for l in LANGS], f'<link rel="alternate" hreflang="en-GB" href="{base}"><link rel="alternate" hreflang="x-default" href="{base}">',
                f'<meta name="apple-itunes-app" content="app-id={APP}"><meta name="theme-color" content="#0a0d14"><meta name="robots" content="max-image-preview:large">',
                f'<meta property="og:type" content="website"><meta property="og:site_name" content="Junbi"><meta property="og:title" content="{q(c["title"])}"><meta property="og:description" content="{q(c["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{base}a/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{hl.replace("-", "_")}"><meta name="twitter:card" content="summary_large_image">',
                f'<link rel="preload" as="image" type="image/avif" media="{PHONE}" href="{up}a/hero-s.avif?v={ver("hero-s")}" fetchpriority="high"><link rel="preload" as="image" type="image/avif" media="{WIDE}" href="{up}a/hero.avif?v={ver("hero")}" fetchpriority="high"><link rel="preload" as="font" type="font/woff2" crossorigin href="{up}{first}">',
                f'<link rel="icon" href="{up}{icon}"><link rel="apple-touch-icon" href="{up}{icon}"><style>{fc.replace("@a/", up + "a/")}{css}</style><script type="application/ld+json">{ld(code, url, base)}</script></head><body>']
        os.makedirs(site + '/' + folder, exist_ok=True); open(f'{site}/{folder}index.html', 'w', encoding='utf-8').write(''.join(head) + b + f'<script>{js}</script></body></html>')
    return len(LANGS)
