"""Bàn Văn phòng bản 2 (public/content/art/vp_ban_v2.png) -> game/assets/mh_ban_vp2.webp: xoá nền trắng + bóng đổ, cắt sát bàn."""
import os, numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_assets.py'), encoding='utf8').read().split('\ndef split_columns')[0]
exec(src.replace("os.path.dirname(__file__)", "here"))
im = Image.open(os.path.join(here, '..', 'public', 'content', 'art', 'vp_ban_v2.png')).convert('RGBA')
im = remove_white(im, holes='feet')
a = np.asarray(im)[..., 3]
ys, xs = np.where(a > 200); print('bbox', xs.min(), ys.min(), xs.max(), ys.max(), im.size)
im.save('/tmp/vp2_full.png')
im.resize((1360, 765), Image.LANCZOS).save(os.path.join(here, '..', 'game', 'assets', 'mh_ban_vp2.webp'), quality=90)
