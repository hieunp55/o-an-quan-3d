# Theme "Mô hình làng đất" — góc nhìn nghiêng cả bàn cờ

Ảnh mẫu bạn gửi: cả bàn cờ là một khối mô hình đất sét đặt trên nền trắng, nhìn nghiêng từ trên xuống.
Trong game, ảnh này sẽ là **mặt bàn**, còn quân (dân, quan) là sprite đặt lên từng ô. Vì vậy ảnh phải **không có người nào** trên bàn (người trong ảnh mẫu sẽ trùng với quân của game).

Gửi cho Gemini kèm ảnh mẫu, dùng prompt dưới đây. Lưu file là `ban_mo_hinh.png` (PNG, ngang 16:9, từ 2560 px trở lên), rồi đưa mình.

## Prompt 1: bàn cờ trống (bắt buộc)

```
Use the attached image as the exact style reference (clay / polymer-clay miniature diorama, warm soft lighting, same colours, same camera angle). Redraw the SAME board but with NO people at all and NO game pieces.

Layout, strictly symmetric left-right and top-bottom:
- One flat slab of earth, wide rectangle with softly rounded corners, floating on a pure white background (#FFFFFF), nothing else in the picture.
- Camera: fixed, looking down at about 40 degrees, orthographic-like (almost no perspective distortion), board centred, filling about 90% of the image width, equal white margin around it.
- Top row: 5 identical-size square courtyards in a straight line. Bottom row: 5 identical courtyards, mirror of the top. Each courtyard = a thatched-roof house at the back edge + a clear, EMPTY, flat square of bare earth in front (about 1.3x the house width) surrounded by a low hedge / fence on three sides. The flat earth square must be completely empty so game pieces can be placed on it.
- Courtyards are separated by thin hedges, evenly spaced, same size, same gap.
- Left and right ends: one large red-tiled temple/mandarin house each, with a stone-paved EMPTY forecourt in front (no statues, no people), same size, mirrored.
- Between the two rows: a plain earth lane, narrower than in the reference (about the height of one courtyard).
- No people, no animals, no statues, no hay piles or pots inside the courtyards or forecourts. Small decorations (pots, grass, stones) only at the outer edges of the slab.
- Very soft contact shadow under the slab only, no long cast shadow. Pure white background.
Output: 16:9, 2560x1440 or larger.
```

## Prompt 2: nhân vật cho theme này (tùy chọn)
Giữ nguyên 6 nhân vật dân và quan chibi đã có (hợp phong cách đất sét). Không cần vẽ lại.

## Mình sẽ làm gì khi có ảnh
- Tách nền trắng, đặt ảnh làm mặt bàn 3D; căn 12 ô theo ảnh (5 sân trên, 5 sân dưới, 2 đền quan).
- Camera nghiêng cố định như ảnh mẫu, vẫn kéo xoay nhẹ được.
- Thêm vào Menu hàng "Bối cảnh": Làng quê / Mô hình làng đất. Luật, âm thanh, 2 người dùng chung.
