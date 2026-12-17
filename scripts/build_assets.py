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

def _components(mask):
    """Gán nhãn thành phần liên thông 4 hướng cho vùng True (BFS, dùng cho vùng nhỏ)."""
    from collections import deque
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=np.int32); n = 0
    for y, x in np.argwhere(mask):
        if lab[y, x]: continue
        n += 1; lab[y, x] = n; dq = deque([(y, x)])
        while dq:
            cy, cx = dq.popleft()
            for ny, nx in ((cy+1, cx), (cy-1, cx), (cy, cx+1), (cy, cx-1)):
                if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not lab[ny, nx]:
                    lab[ny, nx] = n; dq.append((ny, nx))
    return lab, n

def remove_white(im, thr=226, holes='obj'):
    """Xóa nền trắng nối với viền ảnh; sau đó xóa bóng đổ nhạt và các lỗ trắng bị bao kín.
    holes='obj': xóa mọi mảng trắng bị bao (nhà, cây). holes='feet': chỉ xóa mảng ở 18% dưới (giữa hai chân)."""
    rgb = np.asarray(im.convert('RGB')).astype(int)
    mn, mx = rgb.min(axis=2), rgb.max(axis=2)
    bg = flood_from_border(mn >= thr)
    soft = (mn >= 200) & ((mx - mn) < 30) & ~bg
    reach = Image.fromarray((bg * 255).astype('uint8'), 'L')
    soft_im = np.asarray(Image.fromarray((soft * 255).astype('uint8'), 'L'))
    for _ in range(60):
        grown = np.asarray(reach.filter(ImageFilter.MaxFilter(3)))
        nxt = np.maximum(np.asarray(reach), np.minimum(grown, soft_im))
        if (nxt == np.asarray(reach)).all(): break
        reach = Image.fromarray(nxt, 'L')
    bg = np.asarray(reach) > 127
    # lỗ trắng bị bao kín
    cand = (mn >= 236) & ((mx - mn) < 16) & ~bg
    if cand.any():
        lab, n = _components(cand)
        ys = np.where(~bg)[0]; top, bot = ys.min(), ys.max()
        for k in range(1, n + 1):
            m = lab == k; area = m.sum()
            if area < 40: continue
            cy = np.argwhere(m)[:, 0].mean()
            if holes == 'obj' or cy > bot - 0.18 * (bot - top):
                bg |= m
    # vệt trắng mảnh sát mép bóng: bỏ điểm sáng, ít bão hòa nằm trong dải 6px quanh vùng đã xóa
    whitish = (mn >= 205) & ((mx - mn) < 36)
    for _ in range(2):
        band = np.asarray(Image.fromarray((bg * 255).astype('uint8'), 'L').filter(ImageFilter.MaxFilter(13))) > 127
        bg = bg | (band & whitish)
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
    im = load(n + '.png'); im.thumbnail((1200, 1200))
    im = remove_white(im, holes='feet')
    views = split_columns(im, 3)
    print(n, 'views', len(views))
    front = trim(views[0])
    save(fit_h(front, h), n + '.webp')
    # mặt bên (quay sang phải người xem) và mặt sau: game đổi ảnh theo góc xoay
    for suf, v in zip(('_s', '_b'), views[1:3]):
        save(fit_h(trim(v), h), n + suf + '.webp')

# --- Nhà, cây, vật phẩm
for n, h in [('nha_dan_ngoi', 420), ('nha_dan_tranh', 420), ('cay_da', 420), ('luy_tre', 360), ('kho_diem', 260)]:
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


# --- Ô dân (gạch + viền đá) và sân ô quan chữ nhật (kéo dài ô dân, lật gương phần giữa)
t = load('o_dan_top.png'); t.thumbnail((512, 512)); t = trim(remove_white(t, 232), 0)
save(t, 'o_dan.webp')



# --- Nhà quan đứng riêng: xóa thêm mảng trắng nhạt còn sót ở chân bệ
im = load('nha_quan_roi.png'); im.thumbnail((1400, 1400)); im = remove_white(im)
arr = np.asarray(im).astype(int); mn, mx = arr[..., :3].min(axis=2), arr[..., :3].max(axis=2)
arr[..., 3] = np.where((mn >= 214) & ((mx - mn) < 24), 0, arr[..., 3])
low = np.arange(arr.shape[0])[:, None] > arr.shape[0] * 0.72   # dải chân bệ: bỏ cả vệt bóng trắng nhạt hơn
warm = (arr[..., 0] - arr[..., 2]) >= 5   # bóng đổ xám ấm; đá bệ ngả xanh (B > R) nên được giữ lại
cand = low & warm & (mn >= 140) & ((mx - mn) < 30)
reach = Image.fromarray(((arr[..., 3] < 20) * 255).astype('uint8'), 'L')   # chỉ ăn lan từ vùng đã trong suốt, giữ nguyên khe vữa trong bệ đá
candm = Image.fromarray((cand * 255).astype('uint8'), 'L')
for _ in range(120):
    nxt = Image.fromarray(np.maximum(np.asarray(reach), np.minimum(np.asarray(reach.filter(ImageFilter.MaxFilter(3))), np.asarray(candm))), 'L')
    if (np.asarray(nxt) == np.asarray(reach)).all(): break
    reach = nxt
arr[..., 3] = np.where(np.asarray(reach) > 127, 0, arr[..., 3]); im = Image.fromarray(arr.astype('uint8'), 'RGBA')
im.putalpha(im.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8)))
save(fit_h(trim(im), 620), 'nha_quan_roi.webp')

# --- Sân ô quan thiết kế riêng (thay bản ghép từ ô dân) + nhà quan đứng riêng
q = load('o_quan_san.png'); q.thumbnail((900, 1500)); q = trim(remove_white(q, 232), 0)
q = fit_h(q, 720); save(q, 'o_pad.webp')

# --- Ô chọn (viền sáng), phông cảnh
o = load('o_dan_top_chon.png'); o.thumbnail((512, 512)); save(o, 'o_chon.webp')
for src, dst in [('o_dan_top_an.png', 'o_an.webp'), ('o_dan_top_khoa.png', 'o_khoa.webp')]:
    o = load(src); o.thumbnail((512, 512)); save(o, dst)
q = load('o_quan_top.png'); q.thumbnail((900, 900)); save(fit_h(trim(remove_white(q, 232)), 640), 'o_quan.webp')
n = load('nen_lang_v3.png').convert('RGB'); W2, H2 = n.size
n.paste(n.crop((W2 - 360, H2 - 190, W2 - 120, H2 - 60)).resize((200, 130)), (W2 - 200, H2 - 130))  # che dấu sao Gemini
n.thumbnail((2048, 2048)); n.save(os.path.join(OUT, 'nen_lang.jpg'), quality=82)

# --- UI: logo, khung điểm (xóa dấu sao góc phải dưới)
for name, size in [('logo', 900), ('khung_diem', 900), ('icon_app', 512)]:
    im = load(name + '.png')
    px = im.load(); w, h = im.size
    for y in range(h - 150, h):
        for x in range(w - 150, w): px[x, y] = (0, 0, 0, 0) if name != 'icon_app' else px[x, y]
    im.thumbnail((size, size)); save(im, name + '.webp')
