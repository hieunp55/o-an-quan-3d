"""Xử lý ảnh gốc (public/content/art) thành sprite/texture nhẹ cho game (game/assets).
Chạy: python3 -I scripts/build_assets.py"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = os.path.join(os.path.dirname(__file__), '..', 'public', 'content', 'art')
OUT = os.path.join(os.path.dirname(__file__), '..', 'game', 'assets')
os.makedirs(OUT, exist_ok=True)

def load(name):
    return Image.open(os.path.join(SRC, name)).convert('RGBA')

def _run_labels(mask, axis):
    """Gán id cho từng đoạn liên tiếp các điểm True dọc theo trục (id 0 = ngoài mask)."""
    m = mask if axis == 1 else mask.T
    start = m & ~np.pad(m, ((0, 0), (1, 0)))[:, :-1]
    lab = np.cumsum(start.ravel()).reshape(m.shape) * m
    return lab if axis == 1 else lab.T

def flood_from_border(mask):
    """Vùng True của mask nối với viền ảnh (lan theo hàng/cột xen kẽ đến khi ổn định)."""
    seed = np.zeros_like(mask); seed[0, :] = seed[-1, :] = seed[:, 0] = seed[:, -1] = True
    reach = seed & mask
    lr, lc = _run_labels(mask, 1), _run_labels(mask, 0)
    while True:
        prev = reach.sum()
        for lab in (lr, lc):
            ids = np.unique(lab[reach]); ids = ids[ids > 0]
            reach = reach | (np.isin(lab, ids) & mask)
        if reach.sum() == prev: return reach

def remove_white(im, thr=226):
    """Xóa nền trắng nối với viền ảnh (không xóa vùng trắng bên trong vật thể)."""
    rgb = np.asarray(im.convert('RGB')).astype(int)
    bg = flood_from_border(rgb.min(axis=2) >= thr)
    # lượt 2: xóa bóng đổ xám nhạt sát vật thể (ít bão hòa, trong dải 18px quanh nền)
    soft = (rgb.min(axis=2) >= 196) & ((rgb.max(axis=2) - rgb.min(axis=2)) < 22) & ~bg
    reach = Image.fromarray((bg * 255).astype('uint8'), 'L')
    soft_im = Image.fromarray((soft * 255).astype('uint8'), 'L')
    for _ in range(22):
        grown = reach.filter(ImageFilter.MaxFilter(3))
        reach = Image.fromarray(np.maximum(np.asarray(reach), np.minimum(np.asarray(grown), np.asarray(soft_im))), 'L')
    bg = np.asarray(reach) > 127
    alpha = np.where(bg, 0, 255).astype('uint8')
    a = Image.fromarray(alpha, 'L').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert('RGBA'); out.putalpha(a)
    return out

def trim(im, pad=2):
    bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    return im.crop((max(bb[0]-pad,0), max(bb[1]-pad,0), min(bb[2]+pad,im.width), min(bb[3]+pad,im.height)))

def fit_h(im, h):
    return im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)

def save(im, name):
    im.save(os.path.join(OUT, name), 'WEBP', quality=88, method=6)
    print('->', name, im.size, os.path.getsize(os.path.join(OUT, name)) // 1024, 'KB')

def split_columns(im, n, min_gap=20):
    """Tách n vùng theo khoảng trống dọc (bảng nhân vật ba góc nhìn)."""
    a = np.asarray(im.getchannel('A')) > 24
    cols = a.any(axis=0)
    segs, start = [], None
    for x, v in enumerate(cols):
        if v and start is None: start = x
        if not v and start is not None:
            segs.append([start, x]); start = None
    if start is not None: segs.append([start, len(cols)])
    merged = []
    for s in segs:
        if merged and s[0] - merged[-1][1] < min_gap: merged[-1][1] = s[1]
        else: merged.append(s)
    merged = [s for s in merged if s[1] - s[0] > 40]
    return [im.crop((s[0], 0, s[1], im.height)) for s in merged[:n]]

# --- Nhân vật: lấy góc nhìn chính diện
chars = {'dan_nam': 380, 'dan_nu': 380, 'dan_cu_ong': 380, 'dan_cu_ba': 380, 'dan_tre_em': 320, 'dan_be_gai': 320, 'quan': 520}
for n, h in chars.items():
    im = load(n + '.png'); im.thumbnail((1700, 1700))
    im = remove_white(im)
    views = split_columns(im, 3)
    print(n, 'views', len(views))
    front = trim(views[0])
    save(fit_h(front, h), n + '.webp')

# --- Nhà, cây, vật phẩm
for n, h in [('nha_dan_ngoi', 420), ('nha_dan_tranh', 420), ('nha_quan', 620), ('cay_da', 420), ('luy_tre', 360), ('kho_diem', 260)]:
    im = load(n + '.png'); im.thumbnail((1400, 1400))
    save(fit_h(trim(remove_white(im)), h), n + '.webp')

# --- Mũi tên: tách trái/phải
im = load('huong_ten.png'); im.thumbnail((1600, 1600))
im = remove_white(im)
top = im.crop((0, 0, im.width, int(im.height * 0.8)))
pieces = split_columns(top, 2, min_gap=30)
for name, p in zip(['mui_ten_trai', 'mui_ten_phai'], pieces):
    save(fit_h(trim(p), 200), name + '.webp')

# --- Hiệu ứng: lưới 3x2 -> vòng sáng, pháo hoa, tiền vàng, lấp lánh, cánh hoa, bụi
im = load('hieu_ung.png')
cw, ch = im.width // 3, im.height // 2
for i, n in enumerate(['fx_vong', 'fx_phaohoa', 'fx_tien', 'fx_laplanh', 'fx_hoa', 'fx_bui']):
    c = im.crop(((i % 3) * cw, (i // 3) * ch, (i % 3 + 1) * cw, (i // 3 + 1) * ch)); c.thumbnail((640, 640))
    save(trim(remove_white(c, 244)), n + '.webp')

# --- Bàn cờ: bỏ dấu sao Gemini (góc phải dưới) bằng cách chép mảng cỏ bên cạnh
b = load('ban_co_top.png').convert('RGB')
W, H = b.size
box = (W - 160, H - 160, W, H)
b.paste(b.crop((box[0] - 260, box[1], box[2] - 260, box[3])), box)
b.thumbnail((2400, 2400)); b.save(os.path.join(OUT, 'ban_co.jpg'), quality=86)
print('-> ban_co.jpg', b.size)

# --- Ô chọn (viền sáng), phông cảnh
o = load('o_dan_top_chon.png'); o.thumbnail((512, 512)); save(o, 'o_chon.webp')
n = load('nen_lang.png').convert('RGB'); n.thumbnail((2048, 2048)); n.save(os.path.join(OUT, 'nen_lang.jpg'), quality=82)

# --- UI: logo, khung điểm (xóa dấu sao góc phải dưới)
for name, size in [('logo', 900), ('khung_diem', 900), ('icon_app', 512)]:
    im = load(name + '.png')
    px = im.load(); w, h = im.size
    for y in range(h - 150, h):
        for x in range(w - 150, w): px[x, y] = (0, 0, 0, 0) if name != 'icon_app' else px[x, y]
    im.thumbnail((size, size)); save(im, name + '.webp')
