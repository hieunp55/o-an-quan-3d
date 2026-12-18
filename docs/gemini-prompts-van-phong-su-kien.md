# Prompt ảnh cho Văn phòng và Tầng thượng: tài liệu, sự kiện Họp giao ban, hộp phạt

Mọi ảnh trong tài liệu này phải là **PNG nền trong suốt thật** (có kênh alpha, không nền trắng, không ô ca-rô vẽ giả).

**Vì sao không xin Gemini nền trong suốt:** Gemini không xuất được kênh alpha, xin "transparent" thường ra nền trắng hoặc ô ca-rô vẽ giả. Nên prompt bên dưới xin **nền hồng sen phẳng `#FF00FF`** (màu không có trên đồ vật), rồi tách nền thành alpha sau khi vẽ (xem mục "Tách nền").

**Cách dùng (đã chạy ngày 18/12/2026):**
1. Mở Gemini, chọn **Images**. Gõ `@golden_hour` trong ô prompt rồi chọn style **golden_hour_anime** trong danh sách Styles (đây là style có sẵn của Gemini, không phải chữ thường).
2. Đặt **Aspect ratio 16:9**, **Resolution 2K**, Format **Image**. Gemini (Nano Banana 3) ra đúng 2720x1530.
3. Đính kèm ảnh tham chiếu của mục đó, dán phần prompt sau `@golden_hour_anime` (bản dưới đây), gửi.
4. Tách nền, kiểm tra trên nền màu, lưu đúng tên file vào `public/content/art/`.

**Kiểm tra trước khi đẩy:** đúng 4 món xếp 1 hàng ngang, cách đều, cùng cỡ (với biển họp: 1 bảng trống), không chữ, nền trong suốt, đặt lên nền xanh lá và nền xanh đậm không thấy viền hồng hay viền trắng.

## Tách nền

Trên ảnh Gemini vừa ra (2720x1530):
1. Lấy màu nền là trung vị các điểm ở 3 hàng/cột sát mép (thường ra `#FF01FF`).
2. Alpha theo khoảng cách màu tới nền: dưới 45 là trong suốt, trên 130 là đặc, ở giữa thì mờ dần; chỉ áp cho vùng nền nối liền với mép ảnh (loang từ mép), nên chi tiết bên trong đồ vật không bị đục lỗ.
3. Bỏ mảng rời nhỏ hơn 0,3% ảnh (dấu sao Gemini ở góc phải dưới, vụn màu).
4. Cả mảng hồng sen nằm kín bên trong đồ vật (lỗ ghim, lỗ kẹp) cũng tách thành trong suốt.
5. Gọt viền 2 px và làm mờ 1 px ở mép, giảm sắc hồng (phần R và B vượt G) trên các điểm mờ, để không còn viền hồng.

---

## 1. Bộ biểu tượng sự kiện: `vp_bieu_tuong.png`

Gồm 4 huy hiệu tròn viền vàng: cúp điện, deadline, hộp phạt, thăng chức. **Đã vẽ, đạt ngay lần đầu** (xem README ảnh).

Ảnh tham chiếu:
- Phong cách huy hiệu tròn viền vàng: [bp_bieu_tuong.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/bp_bieu_tuong.png)

```
@golden_hour_anime Use the attached image as an exact reference for style, size, lighting, material, rim and layout: a row of FOUR round badges on one horizontal line through the middle of the image, evenly spaced, all exactly the same size, each badge centered in its own quarter of the image width, with clear empty space between badges and around the edges. Each badge is a cream-colored disc with the same thick glossy gold rim as the reference, cute chibi 3D clay look. Draw NEW content inside the badges, in this order from left to right: 1) a power cut: a gray electric plug pulled out of a wall socket, a small yellow lightning bolt and a dark unlit light bulb; 2) a deadline: a red alarm clock ringing, with a small blank calendar page behind it; 3) a penalty box: a small cardboard box with a red lid and a slot on top, with two gold coins falling into the slot; 4) a promotion: a gold star medal with a thick green arrow pointing up. Every element stays fully inside its badge. No text, no letters, no numbers, no clock digits anywhere. Wide 16:9 image, 2720x1530. BACKGROUND: one flat solid pure magenta color (#FF00FF) filling the whole image edge to edge, perfectly even, no gradient, no vignette, no floor, no shadow, no reflection, no glow on the background. Do not use pink or magenta anywhere on the badges.
```

## 2. Tài liệu nhân viên cầm: `vp_tai_lieu.png`

Gồm 4 biến thể để nhân viên cầm khi đi: xấp giấy, kẹp hồ sơ, laptop mini, ly cà phê và giấy. **Đã vẽ, đạt ngay lần đầu.**

Ảnh tham chiếu:
- Phong cách và tỉ lệ nhân vật: [cs_dan_nhan_vien_nam.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/cs_dan_nhan_vien_nam.png)

```
@golden_hour_anime Use the attached image as an exact reference for style, lighting, material and scale: cute chibi 3D clay, soft warm light. Draw a row of FOUR small office props on one horizontal line through the middle of the image, evenly spaced, each prop centered in its own quarter of the image width, all four drawn at the same visual size (same height, about one third of the image height), with clear empty space between them and around the edges, seen from a slightly raised front angle, left to right: 1) a neat stack of white documents with thin blue lines and a silver paper clip; 2) a brown clipboard holding one sheet with a big green check mark; 3) a tiny silver laptop, open, with a plain light blue screen; 4) a white paper coffee cup with a brown sleeve and a lid, standing touching one white sheet of paper so the two form one group. No hands, no characters, no text, no letters, no numbers, no logos. Wide 16:9 image, 2720x1530. BACKGROUND: one flat solid pure magenta color (#FF00FF) filling the whole image edge to edge, perfectly even, no gradient, no vignette, no floor, no table, no shadow, no reflection, no glow on the background. Do not use pink or magenta anywhere on the props.
```

## 3. Biển thông báo Họp giao ban: `vp_bien_hop.png`

Một tấm bảng trống để mình ghi chữ lên trong game (bảng họp nền xanh navy, khung vàng). **Đã vẽ, đạt ngay lần đầu.**

Ảnh tham chiếu:
- Màu sắc, chất liệu: [bp_bieu_tuong.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/bp_bieu_tuong.png)

```
@golden_hour_anime Use the attached image only as a reference for material, gold finish and lighting, not for layout: cute chibi 3D clay. Draw ONE wide empty announcement board, seen straight from the front, centered in the image, about 80% of the image width and about one third as tall as it is wide (ratio about 3:1): a navy blue rounded-rectangle panel with a thick glossy gold frame, a small clipboard clip on top center and two tiny gold bolts at the two top corners. The inside of the panel is one plain, smooth, evenly lit navy surface, completely empty: no text, no letters, no numbers, no icons, no lines, no paper. Wide 16:9 image, 2720x1530. BACKGROUND: one flat solid pure magenta color (#FF00FF) filling the whole image edge to edge, perfectly even, no gradient, no vignette, no floor, no wall, no shadow, no reflection, no glow on the background. Do not use pink or magenta anywhere on the board.
```
