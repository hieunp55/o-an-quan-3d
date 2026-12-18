"""Nhân vật theo theme (Biệt phủ bp_*, Công sở cs_*): sheet 3 dáng -> {tên}.webp (trước), {tên}_s.webp (hông), {tên}_b.webp (sau). Chỉ xử lý ảnh đã có."""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_assets.py'), encoding='utf8').read().split('\n# --- Nhân vật')[0]
exec(src.replace("os.path.dirname(__file__)", "here"))
H = {'bp_dan_quan_gia': 380, 'bp_dan_giup_viec': 380, 'bp_dan_lam_vuon': 380, 'bp_dan_dau_bep': 380, 'bp_dan_be_trai': 320, 'bp_dan_be_gai': 320, 'bp_quan': 520,
     'cs_dan_nhan_vien_nam': 380, 'cs_dan_nhan_vien_nu': 380, 'cs_dan_bao_ve': 380, 'cs_dan_thuc_tap': 380, 'cs_dan_lao_cong': 380, 'cs_dan_giao_hang': 380, 'cs_quan': 520,
     'bp_xe_golf_do': 380, 'bp_xe_golf_xanh': 380, 'bp_chu_nha_do': 420, 'bp_chu_nha_xanh': 420}
ART = os.path.join(here, '..', 'public', 'content', 'art')
for n, h in H.items():
    if not os.path.exists(os.path.join(ART, n + '.png')): continue
    im = load(n + '.png'); im.thumbnail((1200, 1200))
    a = np.asarray(im.convert('RGBA'))
    if (a[..., 3] < 10).mean() > 0.2:   # ảnh đã tách nền sẵn: bỏ bóng mờ/nhiễu bán trong suốt
        a = a.copy(); a[..., 3] = np.where(a[..., 3] < 140, 0, a[..., 3]); im = Image.fromarray(a, 'RGBA')
    else:
        im = remove_white(im, holes='feet')
    views = split_columns(im, 3); print(n, 'views', len(views))
    for suf, v in zip(('', '_s', '_b'), views):
        save(fit_h(trim(v), h), n + suf + '.webp')

# --- Biệt phủ: lấp lánh (4 món) và biểu tượng (4 huy hiệu): sheet 4 cột
for n, pre, names in (('fx_lap_lanh_vang', 'bpfx_', ['sao', 'chum', 'vong', 'xu']), ('bp_bieu_tuong', 'bpic_', ['hoboi', 'vuon', 'nhakinh', 'ket'])):
    if not os.path.exists(os.path.join(ART, n + '.png')): continue
    im = load(n + '.png'); im.thumbnail((1600, 1600))
    if pre == 'bpfx_':   # nền trắng: độ đục theo độ "không trắng" để giữ vầng sáng mềm
        a = np.asarray(im.convert('RGB')).astype(int); al = np.clip((255 - a.min(axis=2)) * 2.4, 0, 255).astype('uint8')
        im = Image.fromarray(np.dstack([a.astype('uint8'), al]), 'RGBA')
    else:
        a = np.asarray(im.convert('RGB')).astype(int); bg = flood_from_border(a.min(axis=2) >= 238)
        al = Image.fromarray(((~bg) * 255).astype('uint8'), 'L').filter(ImageFilter.GaussianBlur(0.8))
        im = Image.fromarray(np.dstack([a.astype('uint8'), np.asarray(al)]), 'RGBA')
    W_ = im.width; vs = [im.crop((W_*k//4, 0, W_*(k+1)//4, im.height)) for k in range(4)]; print(n, 'items', len(vs))
    for nm, v in zip(names, vs): save(fit_h(trim(v), 256), pre + nm + '.webp')

# --- Văn phòng: huy hiệu sự kiện (4), đồ cầm tay (4), biển họp: ảnh đã trong suốt thật
def _clean(n, cut=60):
    im = load(n + '.png'); im.thumbnail((1800, 1800))
    a = np.asarray(im.convert('RGBA')).copy(); a[..., 3] = np.where(a[..., 3] < cut, 0, a[..., 3]); return Image.fromarray(a, 'RGBA')
for n, pre, names, h in (('vp_bieu_tuong', 'vpic_', ['dien', 'dl', 'hop', 'thang'], 256), ('vp_tai_lieu', 'vpdoc_', ['1', '2', '3', '4'], 200)):
    if not os.path.exists(os.path.join(ART, n + '.png')): continue
    im = _clean(n); vs = split_columns(im, 4); print(n, 'items', len(vs))
    for nm, v in zip(names, vs): save(fit_h(trim(v), h), pre + nm + '.webp')
if os.path.exists(os.path.join(ART, 'vp_bien_hop.png')):
    im = trim(_clean('vp_bien_hop')); im.thumbnail((900, 900)); save(im, 'vp_bien_hop.webp')
