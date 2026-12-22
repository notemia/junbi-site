#!/usr/bin/env python3
"""Takes the names, countries, places, belts and technique names in every language out of the game's own translation tables (Tools/loc) into game.json.
Usage: python3 _src/landing/pull_game.py [folder of the game's checkout]   (default ~/Documents/git/junbi)."""
import json, os, re, sys
ROOT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/Documents/git/junbi') + '/Tools/loc'
LANGS = {'en': 'en', 'ru': 'ru', 'fr': 'fr', 'de': 'de', 'es': 'es', 'es-mx': 'es-MX', 'pt-br': 'pt-BR', 'pl': 'pl', 'tr': 'tr', 'ar': 'ar', 'ko': 'ko', 'zh-hans': 'zh-Hans', 'zh-hant': 'zh-Hant',
         'ja': 'ja', 'vi': 'vi', 'th': 'th', 'id': 'id', 'it': 'it'}
# id of the fighter: name, country, line about him, signature in plain words (the Russian text is the key of the tables), its Korean name, points of its kicks
F = [('yuna', 'Ким Юна', 'Корея', 'Самая быстрая на ковре: удар в голову — и сразу двит чаги.', 'в голову и удар назад', 'Eolgul dollyeo + dwi chagi', '3 4'),
     ('astrid', 'Астрид Линдквист', 'Швеция', '179 см хладнокровия: держит всех на передней ноге.', 'тройной передней', 'Ap-bal sebeon chagi', '2 2 3'),
     ('lucia', 'Лусия Морено', 'Испания', 'Контратака: читает соперника и отвечает с разворота.', 'круговой и торнадо', 'Dollyeo + dolgae chagi', '2 6'),
     ('amara', 'Камий Лоран', 'Франция', 'Самые длинные ноги турнира и взрывной двит чаги.', 'назад в прыжке и круговой в голову', 'Twieo dwi chagi + dollyeo', '6 3'),
     ('valeria', 'Валерия Риос', 'Мексика', 'Огонь и давление: два доллё подряд, не ставя ногу, и нерё сверху.', 'два круговых и сверху', 'Dubeon dollyeo + naeryeo', '2 2 3'),
     ('tommy', 'Пак Джин-у', 'Корея', 'Действующий чемпион: всё лучшее сразу.', 'два передней и вертушка', 'Ap-bal dubeon + twieo dwi huryeo', '2 3 6'),
     ('gleb', 'Глеб Орлов', 'Россия', 'Циркуль: 190 см и ёп передней ногой.', 'боковой в прыжке и в голову', 'Twieo yeop + eolgul dollyeo', '2 3'),
     ('rafael', 'Рафаэл Лима', 'Бразилия', 'Капкан: ждёт ошибки и наказывает двит чаги.', 'рука и удар назад', 'Jireugi + twieo dwi chagi', '1 4 3'),
     ('kerem', 'Керем Йылдыз', 'Турция', 'Вихрь: круговой в голову и сразу оборот на 360°.', 'круговой и круговой 360°', 'Dollyeo + mom dollyeo', '3 4'),
     ('marcus', 'Маркус Рид', 'США', '188 см: длинная нога меряет дистанцию до головы, потом вертушка.', 'проба, в голову и вертушка', 'Dubeon eolgul + dwi huryeo', '3 6')]
PLACES = {'jeju': 'Чеджу · водопад Чхонджиён', 'paris': 'Париж, Франция', 'chichen': 'Юкатан · Чичен-Ица', 'hanok': 'Ханок, Корея',
          'istanbul': 'Стамбул · Босфор на закате', 'beijing': 'Пекин, Китай'}
BELTS = {'white': 'Белый пояс', 'yellow': 'Жёлтый пояс', 'green': 'Зелёный пояс', 'blue': 'Синий пояс', 'red': 'Красный пояс', 'black': 'Чёрный пояс'}
OPENS = {'yellow': 'Новые удары: топор, крюк и удар назад.', 'blue': 'Новые удары: вертушка в голову и торнадо.', 'red': 'Новые удары: в прыжке.', 'black': 'Новые удары: с оборотом 360° и вертушка в прыжке.'}
LINES = {'exam': 'Пхумсэ Тэгук, бой и разбивание досок. Даны — в Сеуле.', 'buy': 'Одна покупка навсегда. Без подписки и рекламы.', 'sig': 'Коронка', 'score': 'Рука в корпус — 1, нога в корпус — 2, в голову — 3, с разворотом — 4 и 6.',
         'arenas': '<b>17 арен</b>: Рим, Париж, Пекин, Корея, Байкал и другие', 'ten': '<b>10 бойцов</b> из 9 стран, у каждого свой коронный удар'}
ids, src = {}, {}
for line in open(ROOT + '/source.tsv', encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    if len(p) >= 3 and not p[0].startswith('#'): ids.setdefault(p[1], p[0]); src[p[0]] = p[2]
def table(code):
    p = f'{ROOT}/lang/{code}.tsv'; d = {}
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            q = line.rstrip('\n').split('\t')
            if len(q) >= 2: d[q[0]] = q[1]
    return d
out = {}
for lang, code in LANGS.items():
    tab = {**(table('es') if lang == 'es-mx' else {}), **table(code)}; missing = []
    def t(ru):
        if lang == 'ru': return ru
        k = ids[ru]
        if k not in tab and lang != 'en': missing.append(ru)
        return tab.get(k, src[k]).replace('​', '')
    def opens(ru):
        s = re.split(r'\s?[:：]\s?', t(ru), maxsplit=1)[-1].rstrip('.。'); return s[0].upper() + s[1:] if lang != 'tr' or s[0] != 'i' else 'İ' + s[1:]
    out[lang] = dict(fighters=[dict(id=i, name=t(n), country=t(c), bio=t(b), sig=t(s), ko=k, pts=p) for i, n, c, b, s, k, p in F], places={k: t(v) for k, v in PLACES.items()},
                     belts={k: t(v) for k, v in BELTS.items()}, opens={k: opens(v) for k, v in OPENS.items()}, **{k: re.sub('</?b>', '', t(v)) for k, v in LINES.items()})
    if missing: print(lang, 'not translated in the game:', missing)
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + '/game.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(out), 'languages')
