# Prompt ảnh nền hiện đại (Biệt phủ, Công sở, Văn phòng)

Ba ảnh nền đặt phía sau bàn cờ hiện đại. Bàn cờ nằm giữa và chiếm gần hết chiều ngang, nên cảnh đẹp dồn lên dải trên cùng và dải dưới cùng, còn dải giữa để trống và phẳng.

Cách làm cho mỗi ảnh:
1. Tải 2 ảnh tham chiếu ghi ở đầu prompt (bấm link, rồi bấm nút tải xuống ở góc phải).
2. Gửi cả 2 ảnh cho Gemini cùng với prompt (copy nguyên khối chữ trong ô).
3. Lưu ảnh đúng tên file ghi ở đầu mục, khổ 16:9, từ 2560x1440 trở lên, rồi đẩy vào `public/content/art/`.

Kiểm tra trước khi gửi: lấy một thanh ngang che dải từ 30% đến 88% chiều cao ảnh. Phần bị che phải trống hoàn toàn từ mép trái sang mép phải.

---

## 1. Khu biệt thự ven hồ (cho Biệt phủ): `nen_biet_thu.png`

Ảnh tham chiếu:
- Phong cách và bàn cờ: [bp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/bp_ban.png)
- Bố cục mẫu: [nen_cho_huyen.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_cho_huyen.png)

```
Ảnh nền 16:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh nắng sáng sớm vàng ấm. Nhìn từ trên cao chếch khoảng 50 độ xuống một khu biệt thự cao cấp ven hồ ở Việt Nam ngày nay. Giữ đúng phong cách, chất liệu và ánh sáng như ảnh bàn cờ biệt phủ đính kèm (ảnh 1). Bố cục chia dải giống ảnh chợ huyện đính kèm (ảnh 2), nhưng nội dung là khu biệt thự hiện đại.

BỐ CỤC BẮT BUỘC (chiều cao ảnh chia theo phần trăm):
- 0 đến 30% phía trên: ở xa là một hồ nước xanh trong có cầu gỗ nhỏ, dãy biệt thự xen kẽ kiểu hiện đại mái bằng kính và kiểu Pháp mái ngói đỏ, hàng cọ và cây xanh cắt tỉa, đường nội khu cong, đồi xanh nhạt và bầu trời có mây trắng. Đây là nơi tập trung chi tiết.
- 30 đến 88% ở giữa: MỘT sân lát đá granite màu kem sáng PHẲNG, mạch đá mờ, TRẢI LIỀN TỪ MÉP TRÁI ĐẾN MÉP PHẢI của ảnh, độ tương phản rất thấp, ánh sáng đều. Trong dải này TUYỆT ĐỐI không có cây, bồn hoa, đèn, bàn ghế, xe, người hay vật thể nào, kể cả sát hai mép trái phải.
- 88 đến 100% phía dưới: chỉ có mép bồn hoa, chậu cây cảnh, vài cây đèn sân vườn thấp và một góc hồ bơi nhỏ nhìn từ trên, nằm sát mép dưới, kích thước nhỏ, không lấn lên quá 12% chiều cao.
- Hai góc trên: một cây bàng lá xanh lớn ở góc trên trái, khóm cọ ở góc trên phải, gốc nằm trong 30% phía trên.
KHÔNG có: chữ (kể cả bảng hiệu có chữ), logo, khung viền, watermark, người, nhân vật, bàn cờ.
```

---

## 2. Phố trung tâm (cho Công sở): `nen_pho.png`

Ảnh tham chiếu:
- Phong cách và bàn cờ: [cs_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/cs_ban.png)
- Bố cục mẫu: [nen_cho_huyen.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_cho_huyen.png)

```
Ảnh nền 16:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh nắng sáng sớm vàng ấm. Nhìn từ trên cao chếch khoảng 50 độ xuống một quảng trường ở trung tâm thành phố Việt Nam ngày nay. Giữ đúng phong cách, chất liệu và ánh sáng như ảnh bàn cờ công sở đính kèm (ảnh 1). Bố cục chia dải giống ảnh chợ huyện đính kèm (ảnh 2), nhưng nội dung là phố hiện đại.

BỐ CỤC BẮT BUỘC (chiều cao ảnh chia theo phần trăm):
- 0 đến 30% phía trên: ở xa là các tòa nhà văn phòng cao tầng mặt kính xanh, vài tòa nhà kiểu Pháp màu vàng, một tuyến metro trên cao, hàng cây sấu và cây xanh dọc phố, vài chiếc xe buýt và taxi nhỏ trên đường, bầu trời có mây trắng và vài cánh chim. Đây là nơi tập trung chi tiết.
- 30 đến 88% ở giữa: MỘT mặt quảng trường lát đá xám nhạt PHẲNG, mạch đá mờ, TRẢI LIỀN TỪ MÉP TRÁI ĐẾN MÉP PHẢI của ảnh, độ tương phản rất thấp, ánh sáng đều. Trong dải này TUYỆT ĐỐI không có cây, ghế, đèn, xe, đài phun nước, người hay vật thể nào, kể cả sát hai mép trái phải.
- 88 đến 100% phía dưới: chỉ có mép ghế đá, chậu cây tròn, vài chiếc xe đạp dựng và một quầy cà phê nhỏ không chữ nhìn từ trên, nằm sát mép dưới, kích thước nhỏ, không lấn lên quá 12% chiều cao.
- Hai góc trên: một cây xà cừ lớn ở góc trên trái, một tòa nhà kính cao ở góc trên phải, chân nằm trong 30% phía trên.
KHÔNG có: chữ (kể cả bảng hiệu, biển quảng cáo có chữ), logo, khung viền, watermark, người, nhân vật, bàn cờ.
```

---

## 3. Tầng văn phòng cao (cho Văn phòng): `nen_van_phong.png`

Ảnh tham chiếu:
- Phong cách và bàn cờ: [vp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/vp_ban.png)
- Bố cục mẫu: [nen_cho_huyen.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_cho_huyen.png)

```
Ảnh nền 16:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh nắng sáng sớm vàng ấm chiếu qua cửa kính. Nhìn từ trên cao chếch khoảng 50 độ vào bên trong một tầng văn phòng hiện đại rộng ở tầng cao của một tòa nhà ở Việt Nam. Giữ đúng phong cách, chất liệu và ánh sáng như ảnh bàn cờ văn phòng đính kèm (ảnh 1). Bố cục chia dải giống ảnh chợ huyện đính kèm (ảnh 2), nhưng nội dung là trong nhà.

BỐ CỤC BẮT BUỘC (chiều cao ảnh chia theo phần trăm):
- 0 đến 30% phía trên: một bức vách kính lớn chạy suốt chiều ngang, nhìn ra đường chân trời thành phố với các tòa nhà cao tầng, dòng sông và bầu trời có mây. Trước vách kính là dãy chậu cây xanh lớn, kệ sách gỗ thấp, một góc pantry nhỏ với máy pha cà phê. Đây là nơi tập trung chi tiết.
- 30 đến 88% ở giữa: MỘT mặt sàn gỗ sáng màu PHẲNG, vân gỗ mờ, TRẢI LIỀN TỪ MÉP TRÁI ĐẾN MÉP PHẢI của ảnh, độ tương phản rất thấp, ánh sáng đều. Trong dải này TUYỆT ĐỐI không có bàn, ghế, thảm, cây, dây điện, người hay vật thể nào, kể cả sát hai mép trái phải.
- 88 đến 100% phía dưới: chỉ có mép bàn làm việc gỗ nhìn từ trên với laptop, cốc cà phê, chậu sen đá, sổ tay và bút, nằm sát mép dưới, kích thước nhỏ, không lấn lên quá 12% chiều cao.
- Hai góc trên: chậu cây bàng Singapore lớn ở góc trên trái, chậu cây kim tiền lớn ở góc trên phải, chậu nằm trong 30% phía trên.
KHÔNG có: chữ (kể cả màn hình hay bảng có chữ), logo, khung viền, watermark, người, nhân vật, bàn cờ.
```

---

## Mình sẽ làm gì khi có ảnh
Game đã chờ sẵn 3 tên file này. Khi ảnh có trong repo, hàng "Nền" trong menu hiện thêm "Biệt thự ven hồ", "Phố trung tâm", "Tầng văn phòng". Mỗi bối cảnh hiện đại tự dùng nền hợp với nó; bạn vẫn đổi được sang nền khác.
