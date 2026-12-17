"""Tạo ảnh bàn cờ theme "mô hình" (game/assets/mh_ban1.webp, mh_ban2.webp) từ public/content/art/ban_mo_hinh_*.png"""
import os, numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_assets.py'), encoding='utf8').read().split('\ndef split_columns')[0]
exec(src.replace("os.path.dirname(__file__)", "here"))
for n in (1, 2):
    im = Image.open(os.path.join(here, '..', 'public', 'content', 'art', f'ban_mo_hinh_{n}.png')).convert('RGBA')
    w, h = im.size
    px = im.load()
    for y in range(h - 160, h):          # xóa dấu sao Gemini ở góc dưới phải
        for x in range(w - 160, w): px[x, y] = (255, 255, 255, 0)
    if n == 1:
        im = remove_white(im, holes='feet')
    im = im.resize((2048, round(2048 * h / w)), Image.LANCZOS)
    save(im, f'mh_ban{n}.webp')
