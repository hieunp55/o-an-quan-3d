"""Ảnh khung mẫu cho Gemini vẽ nền quanh bàn cờ tách riêng.
Khổ 2560x1097 (21:9, cùng tỉ lệ ảnh cảnh 1493x640). Bàn cờ (bỏ bóng mờ) dán đúng chỗ sẽ hiện trong game:
phần bàn rộng 82% khổ, căn giữa, đáy bàn ở 98,5% chiều cao. Vị trí ghi ra docs/khung/khung.json để game dùng."""
from PIL import Image
import json, os
R = os.path.join(os.path.dirname(__file__), '..')
CW, CH = 2560, 1097
out = {}
for th, f in [('villa', 'bp_ban'), ('office', 'cs_ban'), ('office2', 'vp_ban')]:
    im = Image.open(os.path.join(R, 'public/content/art', f + '.png')).convert('RGBA')
    a = im.split()[3].point(lambda v: 255 if v > 200 else 0)
    x0, y0, x1, y1 = a.getbbox()
    s = 0.82 * CW / (x1 - x0)
    W, H = round(im.width * s), round(im.height * s)
    bx = round(CW / 2 - (x0 + x1) / 2 * s); by = round(CH * 0.985 - y1 * s)
    c = Image.new('RGBA', (CW, CH), (128, 128, 128, 255))
    c.alpha_composite(im.resize((W, H), Image.LANCZOS), (bx, by)) if bx >= 0 and by >= 0 else c.paste(im.resize((W, H), Image.LANCZOS), (bx, by), im.resize((W, H), Image.LANCZOS))
    c.convert('RGB').save(os.path.join(R, 'docs/khung', f'khung_{f}.png'))
    out[th] = {'x': bx / CW, 'y': by / CH, 'w': W / CW, 'h': H / CH, 'top': (by + y0 * s) / CH}
    print(th, out[th])
json.dump(out, open(os.path.join(R, 'docs/khung/khung.json'), 'w'), indent=1)
