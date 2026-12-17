"""Vẽ mũi tên kiểu hiện đại (xanh bóng, viền trắng) cho Biệt phủ / Công sở / Văn phòng."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
OUT = os.path.join(os.path.dirname(__file__), '..', 'game', 'assets')
S = 4; W, H = 251 * S, 200 * S
def poly(sc=1.0):
    cx, cy = W / 2, H / 2
    pts = [(30, 70), (128, 70), (128, 22), (228, 100), (128, 178), (128, 130), (30, 130)]
    return [(cx + (x * S - cx) * sc, cy + (y * S - cy) * sc) for x, y in pts]
def mask(p, grow=0):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); d.polygon(p, fill=255)
    if grow: m = m.filter(ImageFilter.MaxFilter(grow * 2 + 1))
    return m.filter(ImageFilter.GaussianBlur(S * 1.2))
base = Image.new('RGBA', (W, H), (0, 0, 0, 0))
# bóng đổ
sh = mask(poly(), 9 * S // 2).filter(ImageFilter.GaussianBlur(10 * S))
shadow = Image.new('RGBA', (W, H), (10, 30, 60, 0)); shadow.putalpha(sh.point(lambda v: v * 0.55))
base.alpha_composite(shadow, (0, 4 * S))
# viền trắng
outer = mask(poly(), 7 * S)
white = Image.new('RGBA', (W, H), (255, 255, 255, 0)); white.putalpha(outer); base.alpha_composite(white)
# thân gradient xanh ngọc -> xanh dương
inner = mask(poly())
grad = Image.new('RGBA', (W, H))
gd = ImageDraw.Draw(grad)
for y in range(H):
    t = y / H
    c = tuple(int(a + (b - a) * t) for a, b in zip((70, 215, 255), (24, 92, 200)))
    gd.line([(0, y), (W, y)], fill=c + (255,))
grad.putalpha(inner); base.alpha_composite(grad)
# vệt bóng phía trên
hl = Image.new('L', (W, H), 0); ImageDraw.Draw(hl).rectangle([0, 0, W, int(H * 0.47)], fill=110)
hl = ImageChops.multiply(hl, mask(poly(0.86))).filter(ImageFilter.GaussianBlur(3 * S))
gl = Image.new('RGBA', (W, H), (255, 255, 255, 0)); gl.putalpha(hl); base.alpha_composite(gl)
im = base.resize((251, 200), Image.LANCZOS)
im.save(os.path.join(OUT, 'mui_hd_phai.webp'), quality=92)
im.transpose(Image.FLIP_LEFT_RIGHT).save(os.path.join(OUT, 'mui_hd_trai.webp'), quality=92)
print('-> mui_hd_phai.webp, mui_hd_trai.webp')
