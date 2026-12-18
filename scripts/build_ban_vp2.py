"""Bàn Văn phòng (public/content/art/vp_ban_v3.png, đã có nền trong suốt) -> game/assets/mh_ban_vp2.webp.
Cắt sát bàn: gốc (40,300), rộng 2650, cao 1070 px; thu về 1800x727. Toạ độ ô trong index.html (MHCS_VP2) theo pixel ảnh cắt."""
import os
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(here, '..', 'public', 'content', 'art', 'vp_ban_v3.png')).convert('RGBA')
im = im.crop((40, 300, 2690, 1370))
im.resize((1800, round(1800 * im.height / im.width)), Image.LANCZOS).save(os.path.join(here, '..', 'game', 'assets', 'mh_ban_vp2.webp'), quality=92)
print(im.size)
