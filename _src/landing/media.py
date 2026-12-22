#!/usr/bin/env python3
"""Cuts the landing page's pictures and the hero replay out of the promo takes (~/Documents/Junbi-promo) into _src/landing/media.
Run once, or when a picture changes: python3 _src/landing/media.py [hero|places|fighters]. Needs ffmpeg and Pillow (with AVIF)."""
import os, subprocess, sys, tempfile, glob
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/media'; P = os.path.expanduser('~/Documents/Junbi-promo')
GAME = os.path.expanduser('~/Documents/git/junbi')
TRAILER = P + '/2026-12-10-youtube/junbi_trailer_en_4k.mp4'; A = P + '/2026-12-21-shorts/takes_4k/'; B = P + '/2026-12-28-shorts/takes_4k/'
# the hero: the first shot of the trailer (Rio, Park Jin-woo's turning kick to Rafael Lima's head), frames 6-54 without the two white flashes of the contact
FIRST, LAST, FLASH, POSTER = 6, 54, (30, 31), 33
# the trailer's grade turns the beach lime: sand back to gold, the doboks back to white
WARM = 'selectivecolor=yellows=-0.35 0.12 -0.12 0:greens=0 0.1 0 0,colorbalance=rh=0.02:gh=-0.01:bh=0.03,eq=saturation=1.05'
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
        ff('-i', TRAILER, '-vf', WARM, '-frames:v', LAST, '-start_number', 1, f'{t}/a%03d.png')
        keep = [n for n in range(FIRST, LAST + 1) if n not in FLASH]
        for i, n in enumerate(keep): os.rename(f'{t}/a{n:03d}.png', f'{t}/k{i:03d}.png')
        im = Image.open(f'{t}/k{keep.index(POSTER):03d}.png').convert('RGB'); x, w = PHONE
        save(im, 'hero', (1920, 1080), (58, 78)); save(im.crop((x, 0, x + w, 2160)), 'hero-s', (1200, 960), (54, 74))
        im.crop((0, 72, 3840, 2088)).resize((1200, 630), Image.LANCZOS).save(f'{OUT}/og.jpg', quality=84, optimize=True, progressive=True)
        # every third frame is a key frame: dragging the replay back and forth has to be instant
        for name, vf, crf in (('hero', 'scale=1600:900:flags=lanczos', 27), ('hero-s', f'crop={w}:2160:{x}:0,scale=1000:800:flags=lanczos', 28)):
            ff('-framerate', 30, '-i', f'{t}/k%03d.png', '-vf', vf + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', crf, '-g', 3, '-bf', 0, '-movflags', '+faststart', '-an', f'{OUT}/{name}.mp4')
            print(name + '.mp4', os.path.getsize(f'{OUT}/{name}.mp4') // 1024, 'KB', len(keep), 'frames, contact at', sum(1 for n in keep if n < FLASH[0]))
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
