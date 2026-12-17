"""Ảnh nhiều góc nhìn cho theme "Mô hình sân gạch 3D": nhà/đền góc chéo (nếu đã vẽ) + danh sách game/assets/views.json.
Ảnh mặt bên/mặt sau của người do build_assets.py xuất (dan_*_s, dan_*_b, quan_s, quan_b)."""
import os, re, json, numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_assets.py'), encoding='utf8').read().split('\ndef split_columns')[0]
exec(src.replace("os.path.dirname(__file__)", "here"))
ART = os.path.join(here, '..', 'public', 'content', 'art')
def art(n):
    im = Image.open(os.path.join(ART, n)).convert('RGBA')
    if (np.asarray(im)[..., 3] < 10).mean() < 0.05: im = remove_white(im, holes='feet')
    return trim(im, 2)
def fit(im, L):
    return im.resize((round(L * im.width / im.height), L) if im.height >= im.width else (L, round(L * im.height / im.width)), Image.LANCZOS)
HOUSES = ['mh_nha_tranh_1', 'mh_nha_tranh_2', 'mh_nha_tranh_3', 'mh_nha_ngoi_do', 'mh_nha_san', 'mh_nha_vang', 'mh_nha_reu']
for k, f in enumerate(HOUSES, 1):
    for suf, d in [('_ph', 'p'), ('_tr', 't'), ('_sau_ph', 'sp'), ('_sau_tr', 'st')]:
        if os.path.exists(os.path.join(ART, f + suf + '.png')): save(fit(art(f + suf + '.png'), 640), f'mh3_nha{k}{d}.webp')
for suf, d in [('_ph', 'p'), ('_tr', 't'), ('_ben_ph', 'bp'), ('_ben_tr', 'bt')]:
    if os.path.exists(os.path.join(ART, 'mh_den_quan' + suf + '.png')):
        t = art('mh_den_quan' + suf + '.png'); save(t.resize((900, round(900 * t.height / t.width)), Image.LANCZOS), f'mh3_den_{d}.webp')
pat = re.compile(r'^((dan_\w+|quan)_[sb]|mh3_nha\d(p|t|sp|st)|mh3_den_(p|t|bp|bt)|(bp|cs)_(dan_[a-z_]+?|quan)(_[sb])?)\.webp$')
names = sorted(f[:-5] for f in os.listdir(OUT) if pat.match(f))
json.dump(names, open(os.path.join(OUT, 'views.json'), 'w')); print('views.json', names)
