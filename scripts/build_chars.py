"""Nhân vật theo theme (Biệt phủ bp_*, Công sở cs_*): sheet 3 dáng -> {tên}.webp (trước), {tên}_s.webp (hông), {tên}_b.webp (sau). Chỉ xử lý ảnh đã có."""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_assets.py'), encoding='utf8').read().split('\n# --- Nhân vật')[0]
exec(src.replace("os.path.dirname(__file__)", "here"))
H = {'bp_dan_quan_gia': 380, 'bp_dan_giup_viec': 380, 'bp_dan_lam_vuon': 380, 'bp_dan_dau_bep': 380, 'bp_dan_be_trai': 320, 'bp_dan_be_gai': 320, 'bp_quan': 520,
     'cs_dan_nhan_vien_nam': 380, 'cs_dan_nhan_vien_nu': 380, 'cs_dan_bao_ve': 380, 'cs_dan_thuc_tap': 380, 'cs_dan_lao_cong': 380, 'cs_dan_giao_hang': 380, 'cs_quan': 520}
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
