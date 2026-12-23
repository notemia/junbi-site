#!/usr/bin/env python3
"""Cuts the landing page's pictures and the hero replay out of the promo takes (~/Documents/Junbi-promo) into _src/landing/media.
Run once, or when a picture changes: python3 _src/landing/media.py [hero|places|fighters]. Needs ffmpeg and Pillow (with AVIF)."""
import json, os, subprocess, sys, tempfile, glob
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/media'; P = os.path.expanduser('~/Documents/Junbi-promo')
GAME = os.path.expanduser('~/Documents/git/junbi')
TAKE = P + '/2026-12-22-landing/yuna_7/take.mp4'; A = P + '/2026-12-21-shorts/takes_4k/'; B = P + '/2026-12-28-shorts/takes_4k/'
# the hero: Kim Yuna's back kick to Park Jin-woo's body in the hanok arena, 4 points, he falls (chosen by the owner, 2026-12-23). The take, under the Unity lock, from the build of 2026-12-21 20:08
# (Builds/mac; later builds have another balance, the same seed is another bout there):
# -junbi-promo bout -junbi-hero yuna -junbi-stage 3 -junbi-arena Hanok -junbi-seed 7 -junbi-round 25 -junbi-diff 2 -junbi-nogear -junbi-nohogu -junbi-promo-size 3840x2160 -junbi-promo-fps 60 -junbi-promo-parts 90.6-94.4
# every frame from FIRST to LAST, none dropped (dropped frames looked like jerks); LAST is before he gets up. HIT the contact, POSTER the still picture; replay.js and page.py read them from media/hero.json
FIRST, LAST, HIT, POSTER, FPS, PTS = 44, 178, 86, 126, 60, 4
GRADE = 'eq=contrast=1.04:saturation=1.04,unsharp=5:5:0.5'
# x offset, width of the phone's 5:4 crop in the 3840 x 2160 frame
PHONE = (930, 2700)
# name: take, second, top of the crop (px of 3840), height of the crop (2160 px wide)
PLACES = {'jeju': (A + 'falls', 6.13, 560, 3000), 'paris': (B + 'paris', 1.25, 560, 3000), 'chichen': (B + 'pyramid', 5.53, 560, 3000),
          'hanok': (A + 'hanok', 5.43, 560, 3000), 'istanbul': (B + 'istanbul', 1.133, 560, 3000), 'beijing': (B + 'beijing', 1.367, 400, 3000), 
          'exam': (A + 'break', 5.7, 0, 2700)}
FIGHTERS = ['yuna', 'astrid', 'lucia', 'amara', 'valeria', 'tommy', 'gleb', 'rafael', 'kerem', 'marcus']
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
def save(im, name, size, q=(50, 72)):
    im = im.convert('RGB').resize(size, Image.LANCZOS)
    im.save(f'{OUT}/{name}.avif', quality=q[0], speed=2); im.save(f'{OUT}/{name}.webp', quality=q[1], method=6)
    print(name, size, os.path.getsize(f'{OUT}/{name}.avif') // 1024, 'KB avif', os.path.getsize(f'{OUT}/{name}.webp') // 1024, 'KB webp')
def hero():
    with tempfile.TemporaryDirectory() as t:
        ff('-i', TAKE, '-vf', f"select='between(n,{FIRST},{LAST})',{GRADE},scale=1920:-1:flags=lanczos", '-fps_mode', 'passthrough', '-start_number', 0, f'{t}/k%03d.png')
        ff('-i', TAKE, '-vf', f"select='eq(n,{POSTER})',{GRADE}", '-frames:v', 1, f'{t}/poster.png')
        im = Image.open(f'{t}/poster.png').convert('RGB'); x, w = PHONE
        save(im, 'hero', (1920, 1080), (58, 78)); save(im.crop((x, 0, x + w, 2160)), 'hero-s', (1200, 960), (54, 74))
        im.crop((0, 72, 3840, 2088)).resize((1200, 630), Image.LANCZOS).save(f'{OUT}/og.jpg', quality=84, optimize=True, progressive=True)
        # a key frame every 0.1 s: dragging the replay back and forth has to be instant
        for name, vf, crf in (('hero', 'scale=1600:900:flags=lanczos', 27), ('hero-s', f'crop={w // 2}:1080:{x // 2}:0,scale=1000:800:flags=lanczos', 29)):
            ff('-framerate', FPS, '-i', f'{t}/k%03d.png', '-vf', vf + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', crf, '-g', 6, '-bf', 0, '-movflags', '+faststart', '-an', f'{OUT}/{name}.mp4')
            print(name + '.mp4', os.path.getsize(f'{OUT}/{name}.mp4') // 1024, 'KB', LAST - FIRST + 1, 'frames, contact at', HIT - FIRST)
        json.dump({'hit': HIT - FIRST, 'rest': POSTER - FIRST, 'end': LAST - FIRST, 'pts': PTS}, open(OUT + '/hero.json', 'w'))
def places():
    with tempfile.TemporaryDirectory() as t:
        for name, (take, sec, top, h) in PLACES.items():
            ff('-ss', sec, '-i', take + '/take.mp4', '-frames:v', 1, f'{t}/p.png'); im = Image.open(f'{t}/p.png').crop((0, top, 2160, top + h))
            save(im, name, (720, round(720 * h / 2160)), (46, 68))
def fighters():
    for f in FIGHTERS: save(Image.open(f'{GAME}/Assets/Junbi/Resources/Portraits/{f}.jpg'), 'f-' + f, (256, 256), (58, 80))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in sys.argv[1:] or ['hero', 'places', 'fighters']: globals()[k]()
