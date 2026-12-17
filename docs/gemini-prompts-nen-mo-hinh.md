# Ảnh nền trang trí cho theme "Mô hình"

Game đã tự đọc file `game/assets/mh_nen.jpg` làm nền sau bàn cờ mô hình (chưa có thì dùng nền kem). Chỉ cần vẽ ảnh, lưu tên `nen_mo_hinh.png` rồi gửi mình, mình đổi sang `mh_nen.jpg` và đẩy lên git.

Bàn cờ nằm giữa, chiếm khoảng 95% chiều ngang và từ 25% đến 80% chiều cao ảnh. Nên phần giữa phải thoáng, đồ trang trí dồn ra rìa. Bàn có thể nghiêng nhẹ trái phải khi xoay.

## Prompt A: bàn thủ công gỗ (hợp với mô hình đất sét)
```
A top-down-ish view (camera about 40 degrees, same as a tabletop diorama photo) of a large warm wooden craft table, 16:9, 2560x1440. Soft natural window light from the upper left, shallow depth of field at the edges. The CENTRE of the image (about 95% of the width and the band from 25% to 80% of the height) must be a plain, calm, evenly lit wooden surface with no objects, no strong lines and no bright spots, because a game board will be placed there. Decorations only near the four corners and the very top and bottom edges: small clay sculpting tools, a few rolled clay coils, a cup of bamboo brushes, a small tea set, a sprig of bamboo leaves, scattered rice grains, a folded cotton cloth. Colours: warm honey wood, cream, terracotta, soft green accents, matching a clay miniature village. Nothing sharp or high-contrast near the centre. No text, no people, no logo.
```

## Prompt B: bàn trà quê (hợp với làng Việt)
```
A 16:9 (2560x1440) tabletop scene in the style of a cozy Vietnamese countryside veranda, seen from about 40 degrees above: a low dark-wood table with a woven bamboo mat, soft warm morning light. The CENTRE (95% of the width, from 25% to 80% of the height) is a clear empty bamboo mat surface with a soft vignette, no objects, nothing high-contrast, as a game board will sit there. Decorations only at the corners and top/bottom edges: a ceramic tea set, a few lotus flowers in a bowl, a conical hat, a bamboo basket, rice stalks, an oil lamp, a few fallen petals. Palette warm cream, brown, muted green, soft red. No text, no people.
```

## Nếu muốn xoay thật (không chỉ nghiêng nhẹ)
Hiện tại xoay là nghiêng ảnh bàn cờ tối đa khoảng 20 độ sang hai bên. Xoay thật vòng quanh cần ảnh bàn nhìn thẳng từ trên xuống (nền sân, hàng rào, đường) và nhà vẽ rời từng cái. Khi bạn muốn làm, mình sẽ viết prompt riêng.
