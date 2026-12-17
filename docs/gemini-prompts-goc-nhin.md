# Ảnh nhiều góc nhìn cho đền quan và nhà (theme "Mô hình sân gạch 3D")

**Mục đích:** khi xoay bàn cờ, nhà và đền phải đứng yên trên bàn. Người xem đi vòng quanh sẽ thấy góc khác của ngôi nhà. Game tự chọn ảnh hợp với góc đang xem.

Người (dân, quan) **không cần vẽ thêm**. Ảnh nhân vật đã có đủ 3 mặt (trước, bên, sau), game đã dùng cả 3.

## Quy ước chung (giống các ảnh trước)
- Kích thước 1024 x 1024 px, riêng đền quan 1400 x 1400. Nền trong suốt hoặc trắng tinh.
- Vật thể chiếm khoảng 85% chiều rộng, đáy nền gạch sát mép dưới, không có bóng đổ dài.
- **Góc máy cao như ảnh gốc** (nhìn xuống khoảng 35 độ). Chỉ đổi hướng nhìn ngang.
- Luôn gửi kèm ảnh gốc làm tham chiếu, để giữ đúng mái, màu, chất liệu và tỉ lệ.
- "Bên phải" và "bên trái" tính theo **người xem**. Ví dụ `_ph`: người xem bước sang phải 45 độ, nên thấy mặt tiền cùng bức tường hồi phía bên phải ảnh.

## 1. Đền quan (quan trọng nhất)
Ảnh tham chiếu: `mh_den_quan.png`.

| File | Góc nhìn |
|---|---|
| `mh_den_quan_ph.png` | chéo 45 độ, người xem đứng lệch sang phải |
| `mh_den_quan_tr.png` | chéo 45 độ, người xem đứng lệch sang trái |
| `mh_den_quan_ben_ph.png` | nhìn ngang hồi bên phải (90 độ), không bắt buộc |
| `mh_den_quan_ben_tr.png` | nhìn ngang hồi bên trái (90 độ), không bắt buộc |

Nếu chỉ vẽ được một phía thì vẽ `_ph`. Game sẽ lật gương để có phía `_tr`.

Prompt cho `mh_den_quan_ph.png`:
```
Use the attached image as exact reference: the same Vietnamese mandarin temple (red-orange glazed tile roof with curled dragon ridge ends, red lacquered wooden columns, carved wooden doors, round "longevity" windows on cream walls, grey stone base with central steps). Same art style, same materials, same colours, same proportions, same height of camera (looking down about 35 degrees).
Rotate the viewpoint 45 degrees to the RIGHT around the building: we now see the front facade in perspective on the left and the right gable side wall on the right, both clearly. The roof corners, ridge ornaments, columns and stone base must turn correctly in 3D, like a real miniature model photographed from a new angle.
Transparent or pure white background, no ground, no shadow beyond the stone base, building centred, 85% of image width, base touching the bottom edge. 1400x1400.
```
Prompt cho `mh_den_quan_tr.png`: dùng prompt trên, đổi `45 degrees to the RIGHT` thành `45 degrees to the LEFT`, và đổi câu sau thành `front facade on the right and the left gable side wall on the left`.

Prompt cho `mh_den_quan_ben_ph.png` (không bắt buộc):
```
Same reference temple, same style, same camera height (looking down about 35 degrees). View from the exact RIGHT SIDE (90 degrees): we see only the right gable wall with its roof hip and curled roof corner, the end of the stone base and the side of the steps; the front facade is seen edge-on on the left. Transparent or pure white background, centred, base at the bottom edge. 1400x1400.
```

## 2. Nhà dân, hàng trên (thấy mặt tiền)
Có 7 nhà: `mh_nha_tranh_1`, `mh_nha_tranh_2`, `mh_nha_tranh_3`, `mh_nha_ngoi_do`, `mh_nha_san`, `mh_nha_vang`, `mh_nha_reu`.
Mỗi nhà vẽ thêm `<tên>_ph.png`. Nếu muốn ánh sáng hai bên khác nhau thì vẽ thêm `<tên>_tr.png`; nếu không có, game lật gương ảnh `_ph`.

Prompt:
```
Use the attached image of the house as exact reference (same house, same roof, same materials, same colours, same proportions, same size, same camera height looking down about 35 degrees). Rotate the viewpoint 45 degrees to the RIGHT around the house: we see the front with its door in perspective on the left and the right side wall on the right. The roof, eaves, posts and base slab must turn correctly in 3D like a real miniature model. Transparent or pure white background, no shadow beyond the base, centred, 85% of width, base at the bottom edge. 1024x1024.
```

## 3. Nhà dân, hàng dưới (thấy mặt sau)
Hàng dưới quay cửa vào sân giữa, nên người xem thấy mặt sau. Mỗi nhà vẽ thêm `<tên>_sau_ph.png`; `_sau_tr.png` không bắt buộc. Tham chiếu là ảnh `<tên>_sau.png`.

Prompt:
```
Use the attached image (the BACK of the house) as exact reference: same house, same back wall with no front door, same roof, colours and proportions, same camera height looking down about 35 degrees. Rotate the viewpoint 45 degrees to the RIGHT around the house: we see the back wall in perspective on the left and the side wall on the right. Transparent or pure white background, no shadow beyond the base, centred, 85% of width, base at the bottom edge. 1024x1024.
```

## Thứ tự nên vẽ
1. `mh_den_quan_ph.png`: chỉ cần ảnh này là đền đã đổi góc khi xoay.
2. `_ph` của 7 nhà hàng trên.
3. `_sau_ph` của 7 nhà hàng dưới.
4. Các ảnh `_tr` và `_ben_*` nếu muốn đẹp hơn.

Bỏ ảnh vào `public/content/art/` rồi báo mình. Ảnh nào chưa có thì game giữ ảnh cũ, không bị lỗi.
