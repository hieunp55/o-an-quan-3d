"""Tách ảnh cảnh liền bàn (mh_canh_*.webp) thành lớp nền đứng yên.
Bàn cờ vẫn dùng ảnh gốc nhưng cắt theo đa giác CUT (index.html, toạ độ pixel ảnh 1493x640).
Ở lớp nền, vùng bàn cờ được lấp bằng màu kéo dài từ mép trên/dưới, làm mờ và tối như bóng đổ,
để khi bàn nghiêng thì khe hở trông như bóng của bàn chứ không lộ bàn cờ thứ hai."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import json, re, os
G = os.path.join(os.path.dirname(__file__), '..', 'game')
html = open(os.path.join(G, 'index.html'), encoding='utf-8').read()
CUT = json.loads(re.search(r'const CUT=(\{.*?\});', html).group(1))
FILES = {'villa': 'bp', 'office': 'cs', 'office2': 'vp', 'office3': 'vpt'}
for th, n in FILES.items():
    im = Image.open(os.path.join(G, 'assets', f'mh_canh_{n}.webp')).convert('RGB')
    W, H = im.size
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in CUT[th]], fill=255)
    px, mp = im.load(), m.load()
    fill = im.copy(); fp = fill.load()
    for x in range(W):
        ys = [y for y in range(H) if mp[x, y]]
        if not ys: continue
        y0, y1 = ys[0], ys[-1]; mid = (y0 + y1) / 2
        top = px[x, max(0, y0 - 3)]; bot = px[x, min(H - 1, y1 + 3)]
        for y in ys:
            t = min(1, max(0, (y - y0) / max(1, y1 - y0)))
            c = top if y < mid else bot
            fp[x, y] = c
    fill = fill.filter(ImageFilter.GaussianBlur(18))
    fill = ImageEnhance.Brightness(fill).enhance(0.72)
    mb = m.filter(ImageFilter.GaussianBlur(4))
    out = Image.composite(fill, im, mb)
    out.save(os.path.join(G, 'assets', f'mh_canh_{n}_nen.webp'), quality=85)
    print(th, out.size)
