#!/usr/bin/env python3
"""Cuts the landing page's pictures and the hero replay out of the promo takes (~/Documents/Junbi-promo) into _src/landing/media.
Run once, or when a picture changes: python3 _src/landing/media.py [hero|places|fighters]. Needs ffmpeg and Pillow (with AVIF)."""
import os, subprocess, sys, tempfile, glob
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/media'; P = os.path.expanduser('~/Documents/Junbi-promo')
GAME = os.path.expanduser('~/Documents/git/junbi')
TAKE = P + '/2026-12-22-landing/rio_12/take.mp4'; A = P + '/2026-12-21-shorts/takes_4k/'; B = P + '/2026-12-28-shorts/takes_4k/'
# the hero: Park Jin-woo's jumping spinning hook kick to Rafael Lima's head in Rio, 6 points (game branch claude/aim-foot: the kick's foot in line with the shin). The take, under the Unity lock:
# -junbi-promo bout -junbi-hero rafael -junbi-stage 3 -junbi-arena BrRio -junbi-seed 12 -junbi-round 25 -junbi-diff 2 -junbi-nogear -junbi-nohogu -junbi-promo-size 3840x2160 -junbi-promo-parts 24.7-27.4
# 47 frames, as replay.js expects: the contact (26) is number 24, the still picture (27) number 25; then the held frames are thinned out and every second one is kept, for the game slows down there
KEEP = list(range(2, 28)) + [30, 33] + list(range(36, 73, 2)); HIT, POSTER = 26, 27
# the game's beach is lime: sand back to gold, the doboks back to white
GRADE = 'colorbalance=rm=-0.02:bm=-0.01:rh=-0.04:bh=-0.03,eq=contrast=1.10:gamma=0.98,unsharp=5:5:0.6,selectivecolor=yellows=-0.35 0.12 -0.12 0:greens=0 0.1 0 0,colorbalance=rh=0.02:gh=-0.01:bh=0.03,eq=saturation=1.05'
# x offset, width of the phone's 5:4 crop in the 3840 x 2160 frame
PHONE = (500, 2700)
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
        pick = '+'.join(f'eq(n,{n})' for n in KEEP)
        ff('-i', TAKE, '-vf', f"select='{pick}',{GRADE},scale=1920:-1:flags=lanczos", '-fps_mode', 'passthrough', '-start_number', 0, f'{t}/k%03d.png')
        ff('-i', TAKE, '-vf', f"select='eq(n,{POSTER})',{GRADE}", '-frames:v', 1, f'{t}/poster.png')
        im = Image.open(f'{t}/poster.png').convert('RGB'); x, w = PHONE
        save(im, 'hero', (1920, 1080), (58, 78)); save(im.crop((x, 0, x + w, 2160)), 'hero-s', (1200, 960), (54, 74))
        im.crop((0, 72, 3840, 2088)).resize((1200, 630), Image.LANCZOS).save(f'{OUT}/og.jpg', quality=84, optimize=True, progressive=True)
        # every third frame is a key frame: dragging the replay back and forth has to be instant
        for name, vf, crf in (('hero', 'scale=1600:900:flags=lanczos', 27), ('hero-s', f'crop={w // 2}:1080:{x // 2}:0,scale=1000:800:flags=lanczos', 28)):
            ff('-framerate', 30, '-i', f'{t}/k%03d.png', '-vf', vf + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', crf, '-g', 3, '-bf', 0, '-movflags', '+faststart', '-an', f'{OUT}/{name}.mp4')
            print(name + '.mp4', os.path.getsize(f'{OUT}/{name}.mp4') // 1024, 'KB', len(KEEP), 'frames, contact at', KEEP.index(HIT))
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
