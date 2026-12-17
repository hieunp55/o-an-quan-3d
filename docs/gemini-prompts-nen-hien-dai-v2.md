# Prompt ảnh nền hiện đại, bản 2 (cho màn hình điện thoại dài)

**Vì sao làm lại:** màn điện thoại nằm ngang dài gần gấp 2,6 lần chiều cao, còn bàn cờ chiếm gần hết màn hình. Trên điện thoại chỉ còn thấy khoảng 25% phía trên của ảnh nền và hai mép trái phải. Bản 1 đặt cảnh đẹp tới 30% và có sân rộng ở giữa, nên gần như toàn bộ bị bàn cờ che. Bản 2 dồn hết cảnh lên dải trên cùng (0 đến 25%) và hai cột hai bên, và dùng khổ rộng 21:9.

Game đã được sửa để luôn giữ mép trên của ảnh nền (không cắt mất phần trời và phố nữa).

Cách làm cho mỗi ảnh:
1. Tải 2 ảnh tham chiếu ở đầu mục (bấm link, rồi bấm nút tải xuống ở góc phải).
2. Gửi cả 2 ảnh cho Gemini cùng prompt (copy nguyên khối chữ trong ô).
3. Lưu đúng tên file ghi ở đầu mục, **khổ 21:9, từ 3360x1440 trở lên** (nếu Gemini chỉ cho 16:9 thì vẫn dùng được), rồi gửi lại cho mình hoặc đẩy vào `public/content/art/` (ghi đè file cũ).

Kiểm tra trước khi gửi: che phần từ 25% chiều cao trở xuống (trừ hai mép trái phải) bằng một tấm chắn. Phần bị che phải trống hoàn toàn.

---

## 1. Khu biệt thự ven hồ (cho Biệt phủ): `nen_biet_thu.png`

Ảnh tham chiếu:
- Phong cách: [bp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/bp_ban.png)
- Ảnh nền bản 1 (để Gemini sửa lại bố cục): [nen_biet_thu.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_biet_thu.png)

```
Vẽ lại ảnh nền thứ 2 đính kèm thành ảnh nền mới khổ 21:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh nắng sáng sớm vàng ấm, giữ đúng phong cách và chất liệu như ảnh bàn cờ thứ 1 đính kèm. Nhìn từ trên cao chếch khoảng 50 độ xuống khu biệt thự cao cấp ven hồ ở Việt Nam ngày nay. Khác với ảnh thứ 2: toàn bộ cảnh phải dồn lên sát mép trên, còn phần lớn ảnh là mặt sàn trống.

BỐ CỤC BẮT BUỘC (đo theo phần trăm chiều cao và chiều rộng ảnh):
- 0 đến 25% chiều cao (dải trên cùng): đặt TOÀN BỘ cảnh đẹp ở đây, trải đều suốt chiều ngang từ mép trái sang mép phải, vật thể nhỏ vừa phải để dải này không quá chật. Hồ nước xanh trong có cầu gỗ cong ở giữa, dãy biệt thự xen kẽ kiểu hiện đại mái bằng kính và kiểu Pháp mái ngói đỏ, hàng cọ, đồi xanh nhạt, bầu trời có mây trắng. Đường chân trời nằm ở khoảng 8% chiều cao.
- Hai cột hai bên (0 đến 12% và 88 đến 100% chiều rộng): từ dải trên kéo xuống tới khoảng 70% chiều cao được phép có vật cao như cây cọ cao, cây bàng lá xanh, một góc biệt thự mái ngói đỏ, để lộ ra ở hai bên trên màn hình điện thoại dài.
- Phần còn lại (từ 25% xuống tới đáy, giữa hai cột bên): một sân lát đá granite màu kem sáng, mạch đá thật mờ, PHẲNG, TRẢI LIỀN, độ tương phản rất thấp, ánh sáng đều. Ở đây TUYỆT ĐỐI không có vật thể nào, không bóng đổ lớn, không lan can, không bậc thềm, không vạch kẻ. Không đặt đồ trang trí ở mép dưới (bàn cờ sẽ che hết phần này).
KHÔNG có: chữ (kể cả bảng hiệu), logo, khung viền, watermark, người, nhân vật, bàn cờ.
```

---

## 2. Phố trung tâm (cho Công sở): `nen_pho.png`

Ảnh tham chiếu:
- Phong cách: [cs_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/cs_ban.png)
- Ảnh nền bản 1 (để Gemini sửa lại bố cục): [nen_pho.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_pho.png)

```
Vẽ lại ảnh nền thứ 2 đính kèm thành ảnh nền mới khổ 21:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh nắng sáng sớm vàng ấm, giữ đúng phong cách và chất liệu như ảnh bàn cờ thứ 1 đính kèm. Nhìn từ trên cao chếch khoảng 50 độ xuống trung tâm thành phố Việt Nam ngày nay. Khác với ảnh thứ 2: toàn bộ cảnh phải dồn lên sát mép trên, còn phần lớn ảnh là mặt sàn trống.

BỐ CỤC BẮT BUỘC (đo theo phần trăm chiều cao và chiều rộng ảnh):
- 0 đến 25% chiều cao (dải trên cùng): đặt TOÀN BỘ cảnh đẹp ở đây, trải đều suốt chiều ngang từ mép trái sang mép phải, vật thể nhỏ vừa phải để dải này không quá chật. Hàng tòa nhà văn phòng cao tầng mặt kính xanh xen tòa nhà kiểu Pháp màu vàng, tuyến metro trên cao, hàng cây xanh, vài xe buýt và taxi nhỏ, bầu trời có mây và vài cánh chim. Đường chân trời nằm ở khoảng 8% chiều cao.
- Hai cột hai bên (0 đến 12% và 88 đến 100% chiều rộng): từ dải trên kéo xuống tới khoảng 70% chiều cao được phép có vật cao như tòa nhà kính cao, cây xà cừ lớn, để lộ ra ở hai bên trên màn hình điện thoại dài.
- Phần còn lại (từ 25% xuống tới đáy, giữa hai cột bên): một mặt quảng trường lát đá xám nhạt, mạch đá thật mờ, PHẲNG, TRẢI LIỀN, độ tương phản rất thấp, ánh sáng đều. Ở đây TUYỆT ĐỐI không có vật thể nào, không bóng đổ lớn, không lan can, không bậc thềm, không vạch kẻ. Không đặt đồ trang trí ở mép dưới (bàn cờ sẽ che hết phần này).
KHÔNG có: chữ (kể cả bảng hiệu), logo, khung viền, watermark, người, nhân vật, bàn cờ.
```

---

## 3. Tầng văn phòng cao (cho Văn phòng): `nen_van_phong.png`

Ảnh tham chiếu:
- Phong cách: [vp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/vp_ban.png)
- Ảnh nền bản 1 (để Gemini sửa lại bố cục): [nen_van_phong.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_van_phong.png)

```
Vẽ lại ảnh nền thứ 2 đính kèm thành ảnh nền mới khổ 21:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh nắng sáng sớm vàng ấm, giữ đúng phong cách và chất liệu như ảnh bàn cờ thứ 1 đính kèm. Nhìn từ trên cao chếch khoảng 50 độ xuống bên trong một tầng văn phòng hiện đại rộng ở tầng cao của tòa nhà ở Việt Nam. Khác với ảnh thứ 2: toàn bộ cảnh phải dồn lên sát mép trên, còn phần lớn ảnh là mặt sàn trống.

BỐ CỤC BẮT BUỘC (đo theo phần trăm chiều cao và chiều rộng ảnh):
- 0 đến 25% chiều cao (dải trên cùng): đặt TOÀN BỘ cảnh đẹp ở đây, trải đều suốt chiều ngang từ mép trái sang mép phải, vật thể nhỏ vừa phải để dải này không quá chật. Một bức vách kính lớn chạy suốt chiều ngang, nhìn ra đường chân trời thành phố với các tòa nhà cao tầng, dòng sông và bầu trời có mây. Chân vách kính nằm ở khoảng 25% chiều cao; dọc chân kính có dãy chậu cây xanh thấp và kệ gỗ thấp.
- Hai cột hai bên (0 đến 12% và 88 đến 100% chiều rộng): từ dải trên kéo xuống tới khoảng 70% chiều cao được phép có vật cao như chậu cây bàng Singapore cao, chậu cây kim tiền cao, cột khung kính, để lộ ra ở hai bên trên màn hình điện thoại dài.
- Phần còn lại (từ 25% xuống tới đáy, giữa hai cột bên): một mặt sàn gỗ sáng màu, vân gỗ thật mờ, PHẲNG, TRẢI LIỀN, độ tương phản rất thấp, ánh sáng đều. Ở đây TUYỆT ĐỐI không có vật thể nào, không bóng đổ lớn, không lan can, không bậc thềm, không vạch kẻ. Không đặt đồ trang trí ở mép dưới (bàn cờ sẽ che hết phần này).
KHÔNG có: chữ (kể cả bảng hiệu), logo, khung viền, watermark, người, nhân vật, bàn cờ.
```
