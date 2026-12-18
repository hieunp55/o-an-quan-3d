"""Bàn Văn phòng bản 2 (public/content/art/vp_ban_v2.png) -> game/assets/mh_ban_vp2.webp (cắt sát bàn 2650x1110, thu 1800x754).
Xoá nền trắng nối với viền, rồi xoá bóng đổ xanh xám (B > R) nối với nền; làm mịn viền để không lem."""
import os, numpy as np
from PIL import Image, ImageFilter
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_assets.py'), encoding='utf8').read().split('\ndef split_columns')[0]
exec(src.replace("os.path.dirname(__file__)", "here"))
im = Image.open(os.path.join(here, '..', 'public', 'content', 'art', 'vp_ban_v2.png')).convert('RGBA')
rgb = np.asarray(im.convert('RGB')).astype(int); R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
mn, mx = rgb.min(2), rgb.max(2)
bg = flood_from_border((mn >= 243) & ((mx - mn) < 14))
bgm = bg.copy()
bgm[1358:, :] = True   # dưới chân bậc thềm chỉ còn bóng đổ
# bỏ mảng nhỏ rời, làm mịn viền
a = Image.fromarray(np.where(bgm, 0, 255).astype('uint8'), 'L')
a = a.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
o = np.asarray(im).copy(); o[..., 3] = np.asarray(a)
out = Image.fromarray(o).crop((40, 300, 2690, 1410))
out.save('/tmp/vp2_full.png')
out = out.resize((1800, 754), Image.LANCZOS)
ca = np.asarray(out).copy(); ys_, xs_ = np.mgrid[0:754, 0:1800]
lim = np.where(ys_ < 520, 1738, np.minimum(1738 + (ys_ - 520) * 1.2, 1800))          # viền phải của bàn; phần bên ngoài là quầng sáng của bóng đổ
ca[..., 3] = np.where(xs_ > lim, 0, ca[..., 3]); out = Image.fromarray(ca)
out.save(os.path.join(here, '..', 'game', 'assets', 'mh_ban_vp2.webp'), quality=90)
