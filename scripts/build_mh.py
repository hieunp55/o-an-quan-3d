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

# theme ảnh Biệt phủ / Công sở (cùng bố cục với ban_mo_hinh_2): chỉ tạo khi đã có ảnh
for k in ('bp', 'cs', 'vp'):
    f = os.path.join(here, '..', 'public', 'content', 'art', f'{k}_ban.png')
    if not os.path.exists(f): continue
    im = Image.open(f).convert('RGBA'); w, h = im.size; px = im.load()
    for y in range(h - 160, h):
        for x in range(w - 160, w): px[x, y] = (255, 255, 255, 0)
    if (np.asarray(im)[..., 3] < 10).mean() < 0.05: im = remove_white(im, holes='feet')
    save(im.resize((2048, round(2048 * h / w)), Image.LANCZOS), f'mh_ban_{k}.webp')

# ===== theme "Mô hình xoay 3D": mặt bàn nhìn từ trên xuống + nhà/đền rời =====
ART = os.path.join(here, '..', 'public', 'content', 'art')
def art(n): return Image.open(os.path.join(ART, n)).convert('RGBA')
b = art('mh_mat_ban_gach.png')
b = remove_white(b, holes='feet')
b = b.resize((2048, round(2048 * b.height / b.width)), Image.LANCZOS)
save(b, 'mh3_ban.webp')
for k, f in enumerate(['mh_nha_tranh_1', 'mh_nha_tranh_2', 'mh_nha_tranh_3', 'mh_nha_ngoi_do', 'mh_nha_san', 'mh_nha_vang', 'mh_nha_reu'], 1):
    im = trim(art(f + '.png'), 2)
    im = im.resize((round(640 * im.width / im.height), 640), Image.LANCZOS) if im.height >= im.width else im.resize((640, round(640 * im.height / im.width)), Image.LANCZOS)
    save(im, f'mh3_nha{k}.webp')
t = trim(art('mh_den_quan.png'), 2)
save(t.resize((900, round(900 * t.height / t.width)), Image.LANCZOS), 'mh3_den.webp')
for src, dst in [('mh_nen_ban_go.png', 'mh3_nen.jpg'), ('mh_nen_chieu_tre.png', 'mh3_nen_chieu.jpg')]:
    im = Image.open(os.path.join(ART, src)).convert('RGB')
    w, h = im.size   # xóa dấu sao Gemini ở góc dưới phải bằng cách chép mảng bên cạnh
    box = (w - 150, h - 150, w - 10, h - 10); patch = im.crop((box[0] - 160, box[1], box[2] - 160, box[3]))
    im.paste(patch, box[:2])
    im.thumbnail((2048, 2048)); im.save(os.path.join(OUT, dst), quality=84); print('->', dst)

# mặt sau của nhà (hàng dưới quay mặt vào đường giữa)
for k, f in enumerate(['mh_nha_tranh_1', 'mh_nha_tranh_2', 'mh_nha_tranh_3', 'mh_nha_ngoi_do', 'mh_nha_san', 'mh_nha_vang', 'mh_nha_reu'], 1):
    im = art(f + '_sau.png')
    if (np.asarray(im)[..., 3] < 10).mean() < 0.05:
        im = remove_white(im, holes='feet')
    im = trim(im, 2)
    im = im.resize((round(640 * im.width / im.height), 640), Image.LANCZOS) if im.height >= im.width else im.resize((640, round(640 * im.height / im.width)), Image.LANCZOS)
    save(im, f'mh3_nha{k}s.webp')

# nền làng chợ huyện
im = Image.open(os.path.join(ART, 'nen_cho_huyen.png')).convert('RGB')
w, h = im.size
box = (w - 150, h - 150, w - 10, h - 10); im.paste(im.crop((box[0] - 160, box[1], box[2] - 160, box[3])), box[:2])
im.thumbnail((2048, 2048)); im.save(os.path.join(OUT, 'nen_cho_huyen.jpg'), quality=84); print('-> nen_cho_huyen.jpg')

# nền hiện đại (Biệt phủ, Công sở, Văn phòng) — chỉ làm khi đã có ảnh
for f in ['nen_biet_thu', 'nen_pho', 'nen_van_phong']:
    src = os.path.join(ART, f + '.png')
    if not os.path.exists(src):
        continue
    im = Image.open(src).convert('RGB')
    w, h = im.size
    box = (w - 150, h - 150, w - 10, h - 10); im.paste(im.crop((box[0] - 160, box[1], box[2] - 160, box[3])), box[:2])
    im.thumbnail((2048, 2048)); im.save(os.path.join(OUT, f + '.jpg'), quality=84); print('->', f + '.jpg')
