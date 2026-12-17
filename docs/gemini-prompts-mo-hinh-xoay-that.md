# Theme "Mô hình": bộ ảnh để xoay thật 360 độ

Bàn cờ hiện tại là một ảnh nghiêng cố định nên chỉ nghiêng nhẹ được. Để xoay thật, game cần dựng bàn như theme làng quê: **mặt bàn nhìn thẳng từ trên xuống** (trải phẳng trong 3D) + **nhà, đền vẽ rời từng cái** (đứng trên mặt bàn, luôn quay mặt về phía camera). Cần 4 nhóm ảnh. Đều dùng ảnh bàn mô hình bạn đã gửi (đất sét, ánh sáng ấm) làm ảnh tham chiếu phong cách. Nên gửi kèm ảnh tham chiếu ở mỗi lần vẽ.

Quy ước chung cho mọi ảnh: phong cách đất sét/polymer clay như ảnh mẫu, ánh sáng ấm mềm từ trên bên trái, không chữ, không người.

---
## Ảnh 1: mặt bàn nhìn thẳng từ trên xuống (bắt buộc, vẽ 2 bản)
Lưu `mh_mat_ban_dat.png` (bản nền đất) và `mh_mat_ban_gach.png` (bản sân gạch). Kích thước đúng **4096 x 1600 px**, nền ngoài bàn trong suốt hoặc trắng tinh.

```
Use the attached clay-diorama board as style reference. Draw a STRICT top-down (camera looking straight down, 90 degrees, orthographic, zero perspective) view of ONLY the flat ground of the board, WITHOUT any houses, temples, people or tall objects. Canvas 4096x1600 px, pure white background outside the slab. Perfectly symmetric left-right and top-bottom, all measurements in pixels:

- Slab: a rounded rectangle covering x 20..4076, y 40..1560, clay edge about 20 px wide, outside colour warm terracotta clay.
- LEFT and RIGHT mandarin forecourts: two identical stone-paved rectangles, x 60..560 (left) and x 3536..4036 (right), y 330..1270. Grey flagstones, low stone balustrade drawn flat along the outer edge. Completely empty.
- 10 people-yards in two rows of 5. Each yard is a PERFECT SQUARE 520x520 px.
  Top row y 190..710. Bottom row y 890..1410.
  Yard x positions (left edges): 600, 1194, 1788, 2382, 2976 (each 520 wide, 74 px gap between yards).
  The ground inside each yard is [DIRT version: smooth bare tan earth / BRICK version: terracotta brick paving], completely empty and flat so game pieces can stand on it. A 40 px wide low green hedge with a few red flowers runs along the outer three sides of every yard (the sides not facing the central lane) and as thin dividers in the 74 px gaps. Draw the hedges flat as seen from above.
- Central lane between the two rows: y 710..890, x 600..3496, [DIRT: raked earth / BRICK: grey flagstones], empty.
- Outside the yards and forecourts (the slab margin) a few small decorations only: grass tufts, pebbles, clay pots, always at least 30 px away from every yard and forecourt.
- No shadows from tall objects, only a very soft inner edge shading. No text.
```
Quan trọng: đúng bố cục và kích thước, vì game sẽ đặt quân dựa theo các toạ độ này. Nếu Gemini vẽ lệch nhiều, gửi mình, mình sẽ chỉnh lại toạ độ theo ảnh.

---
## Ảnh 2: nhà dân vẽ rời (mỗi nhà một ảnh, nền trong suốt)
Mỗi ảnh **1024 x 1024 px**, nền trong suốt (nếu không được thì nền trắng tinh), căn giữa, nhà chiếm khoảng 85% chiều rộng, đáy nhà sát mép dưới ảnh. Cùng góc nhìn: nhìn từ trước, hơi chếch từ trên xuống khoảng 35 độ, không hàng rào, không sân, không cây, không bóng đổ dài (chỉ một vệt bóng mờ nhỏ sát chân nhà).

Prompt chung (đổi phần trong ngoặc cho từng nhà):
```
Use the attached clay-diorama style reference. A single small Vietnamese village house, clay miniature style, seen from the front at about 35 degrees above, centred, filling 85% of the width, base at the bottom edge of a 1024x1024 transparent-background image. NO fence, NO yard, NO tree, NO people, NO long cast shadow. House: [DESCRIPTION].
```
Danh sách [DESCRIPTION], tên file:
- `mh_nha_tranh_1.png`: bản đất, nhà mái tranh vàng, tường đất, cửa gỗ, cửa sổ chấn song.
- `mh_nha_tranh_2.png`: nhà mái tranh thấp, không cửa sổ, hơi nhỏ hơn.
- `mh_nha_tranh_3.png`: nhà mái tranh có hiên nhỏ phía trước.
- `mh_nha_ngoi_do.png`: nhà mái ngói đỏ, tường vôi kem, cửa gỗ nâu.
- `mh_nha_san.png`: nhà sàn gỗ mái tranh, cầu thang nhỏ phía trước.
- `mh_nha_vang.png`: nhà hai tầng tường vàng kiểu Pháp cũ, mái ngói đỏ.
- `mh_nha_reu.png`: nhà ngói cũ phủ rêu xanh.
Cần tối thiểu 3 nhà cho bản đất, 5 nhà cho bản gạch (mình sẽ dùng lặp nếu thiếu).

---
## Ảnh 3: đền quan vẽ rời (1 ảnh, game tự lật cho bên kia)
`mh_den_quan.png`, **1400 x 1400 px**, nền trong suốt, nhìn từ trước chếch 35 độ, cùng phong cách.
```
Use the attached clay-diorama style reference. The large red-tiled mandarin temple/house (same as in the reference: curved roof with upturned corners, red pillars, round window motif, stone stair and low stone base), seen from the front at about 35 degrees above, centred, filling 85% of the width, base touching the bottom edge, on a 1400x1400 transparent background. Only the building and its stone base, NO courtyard paving beyond the base, NO people, NO statues, NO long shadow.
```

---
## Ảnh 4: nền trang trí
Dùng prompt A hoặc B trong [gemini-prompts-nen-mo-hinh.md](gemini-prompts-nen-mo-hinh.md). Khi xoay thật thì nền đứng yên, bàn xoay trên đó.

---
## Mình sẽ làm gì khi có ảnh
Dựng mặt bàn thành mặt phẳng 3D, đặt nhà và đền thành sprite đứng trên đó, đặt 12 ô theo toạ độ trên, bật kéo xoay và zoom như theme làng quê. Thêm vào Menu thành "Mô hình xoay 3D".
