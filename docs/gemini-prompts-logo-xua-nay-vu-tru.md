# Prompt thiết kế lại logo "Ô ĂN QUAN 3D": từ xưa đến nay đến vũ trụ

Logo mới thể hiện hành trình của game: **làng quê xưa → đô thị hiện đại → vũ trụ**. Mọi prompt đều có `@golden_hour_anime`, yêu cầu **nền trong suốt thật** (PNG có kênh alpha, không nền trắng, không ô ca-rô vẽ giả), và chữ đúng dấu tiếng Việt.

**Cách dùng:**
1. Tải ảnh tham chiếu (bấm link, rồi bấm nút tải xuống).
2. Gửi ảnh tham chiếu cho Gemini cùng prompt (copy nguyên khối chữ).
3. Lưu đúng tên file, khổ 2048x2048, rồi đẩy vào `public/content/art/` hoặc gửi lại cho mình.

**Kiểm tra trước khi gửi lại:** chữ đúng "Ô ĂN QUAN" (có dấu mũ trên Ô, dấu á trên Ă, không sai chính tả), có chữ "3D" nhỏ, nền trong suốt (thử đặt lên nền màu, không có viền trắng), không có dấu sao hay chữ ký của Gemini ở góc.

---

## 1. Logo chính: `logo_v2.png`

Ảnh tham chiếu:
- Logo hiện tại (giữ tinh thần chữ và quân chibi): [logo.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/logo.png)
- Quân Quan chibi: [quan.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/quan.png)
- Nhà đình làng (xưa): [nha_quan.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nha_quan.png)

```
@golden_hour_anime Use the attached image 1 as a reference for the lettering spirit and the cute chibi 3D clay style, image 2 for the chibi Mandarin piece, image 3 for the traditional Vietnamese communal house. Design a NEW game logo for the board game "Ô ĂN QUAN 3D", centered, square, with a clear "journey through time" idea from bottom to top: at the BOTTOM a small traditional Vietnamese village base (curved tile roof of a communal house, a bamboo hedge, a few rice stalks) in warm earthy tones; in the MIDDLE the transition: the same house's roof flows upward into modern glass and white skyscrapers, with a few small windows glowing; at the TOP the buildings dissolve into a night sky with a golden crescent moon, tiny stars and a small ringed planet, with a glowing golden ring of light like an orbit around the whole logo. In the center-front stands the cute chibi Mandarin (Quan) piece wearing a gold crown, as the hero. Across the middle, the title text "Ô ĂN QUAN" in big rounded glossy gold 3D letters with a thin dark-brown outline, exact Vietnamese spelling with the circumflex on Ô and the breve on Ă, and a small badge "3D" in deep blue next to it. Cute chibi 3D clay look, soft golden-hour lighting, rich but harmonious colors (warm gold, terracotta red, deep navy blue, white), no other text, no watermark, no signature, no Gemini star. Image size 2048x2048. TRANSPARENT BACKGROUND: real PNG alpha channel, no white background, no checkerboard pattern, no floor, no cast shadow outside the logo.
```

## 2. Biểu tượng ứng dụng: `icon_app_v2.png`

Biểu tượng vuông cho điện thoại và Play Store, không chữ, chỉ hình. Ảnh tham chiếu: logo chính ở mục 1 (gửi lại ảnh logo vừa vẽ được) và [icon_app.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/icon_app.png).

```
@golden_hour_anime Use attached image 1 (the new logo) for subject and colors and image 2 (the old app icon) for the framing. Draw a square app icon, with the subject filling about 80% of the canvas and a safe margin around it: the cute chibi gold-crowned Mandarin piece in the center-front, with a simple three-step background inside a rounded square shape: a traditional tile-roof communal house at the bottom, modern glass towers in the middle, a night sky with a golden crescent moon, stars and a small ringed planet at the top. No text, no letters, no watermark, no Gemini star. Image size 2048x2048. TRANSPARENT BACKGROUND outside the rounded square: real PNG alpha channel, no white background, no checkerboard pattern, no shadow outside the shape.
```

## 3. Logo ngang cho màn tải: `logo_ngang.png`

Phiên bản chữ nằm ngang, gọn hơn, để đặt trên thanh trên cùng và màn tải. Ảnh tham chiếu: logo chính ở mục 1.

```
@golden_hour_anime Use the attached image (the new logo) as an exact reference for style, colors and lettering. Draw a HORIZONTAL version of the logo, wide (ratio about 3:1), centered: on the left a compact emblem (a small chibi gold-crowned Mandarin piece in front of a tiny strip of village roof, glass towers and a crescent moon with a ringed planet, all inside one soft golden ring), on the right the title "Ô ĂN QUAN" in big rounded glossy gold 3D letters with a thin dark-brown outline and a small deep-blue "3D" badge. Exact Vietnamese spelling with the circumflex on Ô and the breve on Ă. No other text, no watermark, no signature, no Gemini star. Image size 2720x1530. TRANSPARENT BACKGROUND: real PNG alpha channel, no white background, no checkerboard pattern, no floor, no cast shadow outside the logo.
```

---

## Bản đã chạy (18/12/2026)

Cả 3 ảnh đều đạt ngay lần vẽ đầu và đã ở `public/content/art/`.

**Vì sao không xin Gemini nền trong suốt:** Gemini chỉ xuất ảnh RGB, không có kênh alpha. Xin "transparent background" thường ra nền trắng hoặc ô ca-rô vẽ giả. Nên bản đã chạy xin **nền hồng sen phẳng `#FF00FF`**, rồi tách nền sau.

**Cài đặt Gemini:** chọn **Images**, gõ `@golden_hour` rồi chọn style **golden_hour_anime** trong danh sách Styles. Tỉ lệ **1:1** cho mục 1 và 2 (ra 2048x2048), **16:9** cho mục 3 (ra 2720x1530), độ phân giải **2K**. Ảnh tham chiếu thu về khoảng 1024 px trên nền trắng.

**Tách nền:** màu nền lấy từ mép ảnh. Vùng hồng sen nối với mép ảnh (và các mảng hồng sen kín bên trong, như lòng chữ Ô) được tách theo đường trộn giữa nền và màu vàng ấm, nên vòng sáng và quầng sáng vàng giữ được độ mờ mà không bị ám hồng. Bỏ các mảng rời xa phần hình (dấu sao Gemini), giảm sắc hồng ở viền 2 px. Kiểm tra trên nền xanh lá và xanh đậm không còn điểm hồng nào.

### 1. `logo_v2.png` (1:1)

Đính kèm: `logo.png`, `quan.png`, `nha_quan.png`.

```
@golden_hour_anime Use the attached image 1 as a reference for the lettering spirit and the cute chibi 3D clay style, image 2 for the chibi Mandarin piece, image 3 for the traditional Vietnamese communal house. Design a NEW game logo for the board game "Ô ĂN QUAN 3D", centered, square, with a clear "journey through time" idea from bottom to top: at the BOTTOM a small traditional Vietnamese village base (curved tile roof of a communal house, a bamboo hedge, a few rice stalks) in warm earthy tones; in the MIDDLE the transition: the same house's roof flows upward into modern glass and white skyscrapers, with a few small windows glowing; at the TOP the buildings dissolve into a night sky with a golden crescent moon, tiny stars and a small ringed planet, with a glowing golden ring of light like an orbit around the whole logo. The night sky is contained inside the logo shape, it does not fill the image. In the center-front stands the cute chibi Mandarin (Quan) piece wearing a gold crown, as the hero. Across the middle, the title text "Ô ĂN QUAN" in big rounded glossy gold 3D letters with a thin dark-brown outline, exact Vietnamese spelling, letter by letter: Ô (O with circumflex hat), Ă (A with breve cup), N, space, Q, U, A, N; and a small badge "3D" in deep blue next to it. Cute chibi 3D clay look, soft golden-hour lighting, rich but harmonious colors (warm gold, terracotta red, deep navy blue, white), no other text, no watermark, no signature, no Gemini star. Image size 2048x2048. BACKGROUND: one flat solid pure magenta color (#FF00FF) filling the whole image edge to edge around the logo, perfectly even, no gradient, no vignette, no floor, no cast shadow, no glow on the background. Do not use pink or magenta anywhere in the logo.
```

### 2. `icon_app_v2.png` (1:1)

Đính kèm: `logo_v2.png` (đặt trên nền trắng), `icon_app.png`.

```
@golden_hour_anime This is a NEW separate image. Use attached image 1 (the new logo) for subject and colors and image 2 (the old app icon) for the framing. Draw a square app icon, with the subject filling about 80% of the canvas and a safe margin around it: the cute chibi gold-crowned Mandarin piece in the center-front, with a simple three-step background inside one rounded square shape with a thin gold border: a traditional tile-roof communal house at the bottom, modern glass towers in the middle, a night sky with a golden crescent moon, stars and a small ringed planet at the top. No text, no letters, no watermark, no Gemini star. Image size 2048x2048. BACKGROUND OUTSIDE the rounded square: one flat solid pure magenta color (#FF00FF) filling the rest of the image edge to edge, perfectly even, no gradient, no vignette, no shadow, no glow outside the shape. Do not use pink or magenta anywhere inside the icon.
```

### 3. `logo_ngang.png` (16:9)

Đính kèm: `logo_v2.png` (đặt trên nền trắng).

```
@golden_hour_anime This is a NEW separate image. Use the attached image (the new logo) as an exact reference for style, colors and lettering. Draw a HORIZONTAL version of the logo, wide (ratio about 3:1), centered in the image with empty space above and below: on the left a compact emblem (a small chibi gold-crowned Mandarin piece in front of a tiny strip of village roof, glass towers and a crescent moon with a ringed planet, all inside one soft golden ring), on the right the title "Ô ĂN QUAN" in big rounded glossy gold 3D letters with a thin dark-brown outline, exact Vietnamese spelling, letter by letter: Ô (O with circumflex hat), Ă (A with breve cup), N, space, Q, U, A, N; and a small deep-blue "3D" badge. No other text, no watermark, no signature, no Gemini star. Wide 16:9 image, 2720x1530. BACKGROUND: one flat solid pure magenta color (#FF00FF) filling the whole image edge to edge around the logo, perfectly even, no gradient, no vignette, no floor, no cast shadow, no glow on the background. Do not use pink or magenta anywhere in the logo.
```
