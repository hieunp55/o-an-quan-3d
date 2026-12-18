# Prompt ảnh nền mới, vẽ quanh bàn cờ tách riêng (bản 3)

**Ý tưởng:** game dùng ảnh bàn cờ riêng (nền trong suốt) đặt lên trên ảnh nền. Lần này mình đã dán sẵn bàn cờ vào đúng chỗ nó sẽ hiện trong game, trên một khung xám khổ 21:9. Gemini chỉ cần vẽ cảnh vào phần xám xung quanh, nên cảnh sẽ khớp góc nhìn với bàn cờ và không có đồ trang trí nào nằm dưới bàn cờ.

Mỗi nền làm **2 bước trong cùng một cuộc trò chuyện** với Gemini:
1. Gửi ảnh khung + prompt bước 1 → Gemini vẽ cảnh quanh bàn cờ (còn bàn cờ trong ảnh).
2. Gửi tiếp prompt bước 2 (không cần gửi lại ảnh) → Gemini xoá bàn cờ, lấp chỗ đó bằng sàn phẳng.

Lưu **cả 2 ảnh**, đúng tên ghi ở mỗi mục, rồi gửi cho mình. Ảnh bước 1 để mình kiểm tra cảnh có khớp không, ảnh bước 2 là ảnh nền dùng trong game.

Cách tải ảnh khung: bấm link, rồi bấm nút tải xuống ở góc phải.

Kiểm tra trước khi gửi:
- Ảnh phải giữ khổ ngang 21:9 như ảnh khung, không cắt, không phóng to, bàn cờ ở bước 1 vẫn nằm đúng chỗ cũ.
- Ở bước 2, chỗ bàn cờ cũ chỉ còn mặt sàn trống.

---

## 1. Biệt phủ: `nen_bp_v3_co_ban.png` và `nen_bp_v3.png`

Ảnh khung: [khung_bp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/docs/khung/khung_bp_ban.png)

Bước 1:
```
Ảnh đính kèm là khung bố cục cho game bàn cờ: ở giữa là một bàn cờ mô hình khu biệt thự đã đặt sẵn, phần màu xám xung quanh là chỗ cần vẽ. Hãy vẽ cảnh vào TOÀN BỘ phần màu xám, giữ NGUYÊN bàn cờ: không di chuyển, không phóng to thu nhỏ, không vẽ lại, không đổi màu bàn cờ. Giữ đúng khổ ảnh ngang 21:9 như ảnh gốc, không cắt ảnh.
Phong cách: minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, nắng sáng sớm vàng ấm từ bên trái, giống hệt phong cách và góc nhìn của bàn cờ (nhìn từ trên cao chếch xuống khoảng 50 độ, cùng đường phối cảnh).
Cảnh: bàn cờ nằm trên một quảng trường lát đá granite màu kem sáng, phẳng, rộng, trải ra sát mép trái, mép phải và mép dưới ảnh. Mặt quảng trường quanh bàn cờ trống, chỉ có vài chậu cây cảnh thấp ở sát mép ảnh.
Phía sau bàn cờ (dải trên cùng của ảnh, phía trên mép sau bàn cờ): hồ nước xanh trong có cầu gỗ cong, dãy biệt thự Việt Nam ngày nay xen kẽ kiểu hiện đại mái bằng kính và kiểu Pháp mái ngói đỏ, hàng cọ, đồi xanh nhạt, trời xanh mây trắng. Mọi vật phía sau phải nằm XA hơn bàn cờ, nhỏ dần theo phối cảnh, không vật nào chồng lên bàn cờ.
Hai bên trái phải của bàn cờ: cây cọ cao, cây bàng lá xanh, bồn hoa, một góc cổng biệt thự, đứng trên quảng trường và không chạm vào bàn cờ.
KHÔNG có: chữ, bảng hiệu, logo, khung viền, watermark, người, nhân vật. Không để sót chỗ nào màu xám.
```

Bước 2:
```
Giữ nguyên toàn bộ ảnh vừa vẽ, cùng khổ, cùng vị trí mọi vật. Chỉ XOÁ bàn cờ mô hình ở giữa (cả các ngôi nhà, sân, hàng rào trên bàn cờ) và lấp chỗ đó bằng mặt quảng trường lát đá granite màu kem phẳng, trống, liền với phần quảng trường xung quanh, mạch đá mờ, ánh sáng đều, không bóng đổ, không vật thể nào. Không thêm gì khác.
```

---

## 2. Công sở: `nen_cs_v3_co_ban.png` và `nen_cs_v3.png`

Ảnh khung: [khung_cs_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/docs/khung/khung_cs_ban.png)

Bước 1:
```
Ảnh đính kèm là khung bố cục cho game bàn cờ: ở giữa là một bàn cờ mô hình khu công sở đã đặt sẵn, phần màu xám xung quanh là chỗ cần vẽ. Hãy vẽ cảnh vào TOÀN BỘ phần màu xám, giữ NGUYÊN bàn cờ: không di chuyển, không phóng to thu nhỏ, không vẽ lại, không đổi màu bàn cờ. Giữ đúng khổ ảnh ngang 21:9 như ảnh gốc, không cắt ảnh.
Phong cách: minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, nắng chiều vàng ấm, giống hệt phong cách và góc nhìn của bàn cờ (nhìn từ trên cao chếch xuống khoảng 50 độ, cùng đường phối cảnh).
Cảnh: bàn cờ nằm trên một quảng trường trung tâm thành phố lát đá xám nhạt, phẳng, rộng, trải ra sát mép trái, mép phải và mép dưới ảnh. Mặt quảng trường quanh bàn cờ trống, chỉ có vài ghế đá và cây xanh trong bồn ở sát mép ảnh.
Phía sau bàn cờ (dải trên cùng của ảnh, phía trên mép sau bàn cờ): một con đường phố có vài xe ô tô nhỏ, dãy nhà phố Việt Nam nhiều màu, toà nhà hành chính kiểu Pháp màu vàng, vài toà kính cao tầng, tuyến tàu điện trên cao, hàng cây xanh, trời chiều ấm. Mọi vật phía sau phải nằm XA hơn bàn cờ, nhỏ dần theo phối cảnh, không vật nào chồng lên bàn cờ.
Hai bên trái phải của bàn cờ: hàng cây xanh, cột đèn đường, góc một toà văn phòng, đứng trên quảng trường và không chạm vào bàn cờ.
KHÔNG có: chữ, bảng hiệu có chữ, logo, khung viền, watermark, người, nhân vật. Không để sót chỗ nào màu xám.
```

Bước 2:
```
Giữ nguyên toàn bộ ảnh vừa vẽ, cùng khổ, cùng vị trí mọi vật. Chỉ XOÁ bàn cờ mô hình ở giữa (cả các toà nhà, sân, hàng rào trên bàn cờ) và lấp chỗ đó bằng mặt quảng trường lát đá xám nhạt phẳng, trống, liền với phần quảng trường xung quanh, mạch đá mờ, ánh sáng đều, không bóng đổ, không vật thể nào. Không thêm gì khác.
```

---

## 3. Văn phòng (trong toà nhà): `nen_vp_v3_co_ban.png` và `nen_vp_v3.png`

Ảnh khung: [khung_vp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/docs/khung/khung_vp_ban.png)

Bước 1:
```
Ảnh đính kèm là khung bố cục cho game bàn cờ: ở giữa là một bàn cờ mô hình tầng văn phòng đã đặt sẵn, phần màu xám xung quanh là chỗ cần vẽ. Hãy vẽ cảnh vào TOÀN BỘ phần màu xám, giữ NGUYÊN bàn cờ: không di chuyển, không phóng to thu nhỏ, không vẽ lại, không đổi màu bàn cờ. Giữ đúng khổ ảnh ngang 21:9 như ảnh gốc, không cắt ảnh.
Phong cách: ảnh 3D chân thực sáng sủa giống hệt bàn cờ, nắng ban ngày, cùng góc nhìn từ trên cao chếch xuống khoảng 50 độ, cùng đường phối cảnh.
Cảnh: bàn cờ đặt trên sàn sảnh lớn bên trong một toà tháp văn phòng cao cấp. Sàn đá marble màu kem bóng nhẹ, phẳng, rộng, trải ra sát mép trái, mép phải và mép dưới ảnh, quanh bàn cờ để trống, chỉ có vài chậu cây xanh lớn ở sát mép ảnh.
Phía sau bàn cờ (nửa trên của ảnh, phía trên mép sau bàn cờ): vách kính cao từ sàn tới trần nhìn ra thành phố Việt Nam ngày nay với sông và cầu, cụm thang máy ốp đá, một khu tiếp khách nhỏ có sofa. Mọi vật phía sau phải nằm XA hơn bàn cờ, không vật nào chồng lên bàn cờ.
Hai bên trái phải của bàn cờ: cột kính và khung thép của vách kính, cây xanh trong chậu, không chạm vào bàn cờ.
KHÔNG có: chữ, logo, khung viền, watermark, người, nhân vật. Không để sót chỗ nào màu xám.
```

Bước 2:
```
Giữ nguyên toàn bộ ảnh vừa vẽ, cùng khổ, cùng vị trí mọi vật. Chỉ XOÁ bàn cờ mô hình tầng văn phòng ở giữa (cả tường, bàn ghế, cây trên bàn cờ) và lấp chỗ đó bằng sàn đá marble màu kem phẳng, trống, liền với sàn xung quanh, ánh sáng đều, không bóng đổ, không vật thể nào. Không thêm gì khác.
```

---

## 4. Tầng thượng: `nen_vpt_v3_co_ban.png` và `nen_vpt_v3.png`

Ảnh khung: [khung_vp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/docs/khung/khung_vp_ban.png) (dùng chung bàn cờ với Văn phòng)

Bước 1:
```
Ảnh đính kèm là khung bố cục cho game bàn cờ: ở giữa là một bàn cờ mô hình tầng văn phòng đã đặt sẵn, phần màu xám xung quanh là chỗ cần vẽ. Hãy vẽ cảnh vào TOÀN BỘ phần màu xám, giữ NGUYÊN bàn cờ: không di chuyển, không phóng to thu nhỏ, không vẽ lại, không đổi màu bàn cờ. Giữ đúng khổ ảnh ngang 21:9 như ảnh gốc, không cắt ảnh.
Phong cách: ảnh 3D chân thực sáng sủa giống hệt bàn cờ, nắng chiều vàng nhẹ, cùng góc nhìn từ trên cao chếch xuống khoảng 50 độ, cùng đường phối cảnh.
Cảnh: bàn cờ chính là tầng trên cùng không mái của một toà tháp kính cao. Ngay dưới bàn cờ là mái bằng rộng của toà tháp lát gạch xám nhạt phẳng, trải ra sát mép trái, mép phải và mép dưới ảnh, có lan can kính thấp chạy sát mép dưới ảnh, quanh bàn cờ để trống.
Phía sau bàn cờ (nửa trên của ảnh, phía trên mép sau bàn cờ): toàn cảnh thành phố Việt Nam ngày nay nhìn từ trên cao, dòng sông uốn lượn có cầu, nhiều toà cao tầng ở xa, mây trắng, trời chiều ấm. Mọi vật phía sau phải nằm XA và THẤP hơn bàn cờ, không vật nào chồng lên bàn cờ.
Hai bên trái phải của bàn cờ: ngọn hai toà tháp kính khác ở xa, vài chậu cây trên mái, không chạm vào bàn cờ.
KHÔNG có: chữ, logo, khung viền, watermark, người, nhân vật. Không để sót chỗ nào màu xám.
```

Bước 2:
```
Giữ nguyên toàn bộ ảnh vừa vẽ, cùng khổ, cùng vị trí mọi vật. Chỉ XOÁ bàn cờ mô hình tầng văn phòng ở giữa (cả tường, bàn ghế, cây trên bàn cờ) và lấp chỗ đó bằng mái lát gạch xám nhạt phẳng, trống, liền với phần mái xung quanh, ánh sáng đều, không bóng đổ, không vật thể nào. Không thêm gì khác.
```
