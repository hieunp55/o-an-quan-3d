# Prompt nền màn tải game: từ làng quê xưa đến hiện đại

**Màn tải** hiện lúc mở game, luôn nằm ngang (điện thoại dọc thì game tự xoay). Giữa màn có logo, chữ "3D" và thanh tiến trình vàng, nên **vùng giữa ảnh phải thoáng**. Ảnh nền chạy cả bề ngang, kể câu chuyện thời gian từ trái sang phải: làng quê xưa → chợ huyện, phố cổ → thành phố hiện đại.

Cách làm:
1. Tải các ảnh tham chiếu (bấm link, rồi bấm nút tải xuống ở góc phải).
2. Gửi tất cả ảnh tham chiếu cho Gemini cùng prompt (copy nguyên khối chữ).
3. Lưu đúng tên file, khổ **21:9, từ 3360x1440 trở lên** (16:9 vẫn dùng được), gửi lại cho mình hoặc đẩy vào `public/content/art/`. Game sẽ tự dùng khi có file `load_bg` (mình sẽ ghép và làm tối nhẹ để chữ rõ).

Kiểm tra trước khi gửi: che dải giữa ảnh (35% đến 65% chiều ngang, từ 25% đến 85% chiều cao) bằng một tấm chắn. Phần bị che phải gần như trống, chỉ có nền mềm.

---

## 1. Ảnh chính: `load_bg.png`

Ảnh tham chiếu (phong cách và các thời kỳ):
- Làng quê: [canh-lang-que.jpg](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/canh-lang-que.jpg)
- Chợ huyện: [nen_cho_huyen.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_cho_huyen.png)
- Phố hiện đại: [nen_pho.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_pho.png)
- Biệt thự ven hồ: [nen_bp_v3.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_bp_v3.png)
- Toà tháp văn phòng: [nen_vpt_v3.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_vpt_v3.png)

```
Dùng các ảnh đính kèm làm tham chiếu PHONG CÁCH (minh họa 3D hoạt hình như đồ chơi mô hình, bề mặt mịn, màu tươi sáng, ánh sáng ấm) và tham chiếu từng thời kỳ. Vẽ MỘT ảnh nền toàn cảnh khổ 21:9 ngang cho màn hình tải của một game cờ dân gian Việt Nam, kể câu chuyện thời gian của Việt Nam chạy liền mạch từ TRÁI sang PHẢI, nhìn từ trên cao chếch xuống khoảng 35 độ:
- 0 đến 28% chiều ngang (bên trái), LÀNG QUÊ XƯA: đình làng mái ngói cong, lũy tre xanh, cổng làng, nhà tranh vách đất, giếng làng, ruộng lúa vàng, con trâu, người nông dân đội nón lá, khói bếp, trời bình minh vàng cam ấm.
- 28 đến 40%, CHỢ HUYỆN VÀ PHỐ CỔ: chợ quê mái lá, hàng quán, phố cổ nhà ngói thấp tầng, cầu gỗ bắc qua sông, thuyền nhỏ.
- 60 đến 72%, THỜI KỲ ĐÔ THỊ ĐẦU: nhà phố nhiều màu, toà nhà kiểu Pháp màu vàng, đường phố có xe máy và ô tô nhỏ, hàng cây.
- 72 đến 100% (bên phải), HIỆN ĐẠI: khu biệt thự ven hồ, toà tháp kính cao tầng, tuyến tàu điện trên cao, công viên, trời xanh trong nắng sáng.
- Một dòng sông và một con đường mềm mại uốn lượn xuyên suốt từ trái sang phải nối các thời kỳ. Màu trời chuyển dần từ cam ấm (trái) sang xanh trong (phải). Vật thể nhỏ dần về phía xa theo phối cảnh, phần trời ở trên cùng có mây trắng.
BỐ CỤC BẮT BUỘC: vùng giữa ảnh (từ 40% đến 60% chiều ngang, từ 25% đến 85% chiều cao) phải THOÁNG: chỉ là mặt sông, sương mỏng và nền mềm, độ tương phản thấp, không có vật thể nổi bật, không chữ, vì sẽ đặt logo và thanh tiến trình lên trên. Phần dưới cùng (85 đến 100% chiều cao) là đất, cỏ hoặc nước mềm, không chi tiết.
KHÔNG có: chữ, bảng hiệu có chữ, logo, khung viền, watermark, nhân vật to ở gần. Người rất nhỏ ở xa thì được.
```

---

## 2. Bản theo từng bối cảnh (không bắt buộc): game đổi nền màn tải theo bối cảnh bạn đã chọn lần trước

Mỗi bản dùng chung khổ 21:9 và cùng quy tắc vùng giữa thoáng. Gửi kèm ảnh tham chiếu ghi ở mỗi mục.

### 2a. Làng quê: `load_bg_lang.png`
Tham chiếu: [canh-lang-que.jpg](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/canh-lang-que.jpg)
```
Dùng ảnh đính kèm làm tham chiếu phong cách. Vẽ ảnh nền toàn cảnh khổ 21:9 ngang cho màn hình tải game: một làng quê Việt Nam xưa lúc bình minh, minh họa 3D hoạt hình như đồ chơi mô hình, màu ấm. Hai bên trái phải có đình làng mái ngói, lũy tre, nhà tranh, cây đa, ruộng lúa vàng, trâu và người nông dân rất nhỏ ở xa, khói bếp. VÙNG GIỮA ẢNH (40 đến 60% chiều ngang, 25 đến 85% chiều cao) phải THOÁNG: chỉ là con đường đất mờ hoặc ruộng lúa mềm, sương mỏng, không vật thể nổi bật, không chữ, vì sẽ đặt logo lên trên. Phần dưới cùng 15% là cỏ hoặc đất mềm không chi tiết. KHÔNG có chữ, logo, khung viền, watermark.
```

### 2b. Chợ huyện: `load_bg_cho.png`
Tham chiếu: [nen_cho_huyen.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_cho_huyen.png)
```
Dùng ảnh đính kèm làm tham chiếu phong cách. Vẽ ảnh nền toàn cảnh khổ 21:9 ngang cho màn hình tải game: một chợ huyện và phố cổ Việt Nam xưa buổi sáng, minh họa 3D hoạt hình như đồ chơi mô hình, màu ấm. Hai bên trái phải là các dãy hàng quán mái lá và mái ngói, cờ phướn, gánh hàng rong, thuyền trên sông, cầu gỗ cong. VÙNG GIỮA ẢNH (40 đến 60% chiều ngang, 25 đến 85% chiều cao) phải THOÁNG: chỉ là sân gạch hoặc mặt sông phẳng, độ tương phản thấp, không vật thể nổi bật, không chữ, vì sẽ đặt logo lên trên. Phần dưới cùng 15% là sân gạch mềm không chi tiết. KHÔNG có chữ, bảng hiệu có chữ, logo, khung viền, watermark.
```

### 2c. Biệt phủ: `load_bg_biet_phu.png`
Tham chiếu: [nen_bp_v3.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_bp_v3.png)
```
Dùng ảnh đính kèm làm tham chiếu phong cách. Vẽ ảnh nền toàn cảnh khổ 21:9 ngang cho màn hình tải game: khu biệt thự cao cấp ven hồ ở Việt Nam ngày nay lúc sáng sớm, minh họa 3D hoạt hình như đồ chơi mô hình. Hai bên trái phải có biệt thự kiểu Pháp mái ngói đỏ và kiểu hiện đại mái bằng kính, hàng cọ, cầu gỗ cong, đồi xanh xa. VÙNG GIỮA ẢNH (40 đến 60% chiều ngang, 25 đến 85% chiều cao) phải THOÁNG: chỉ là mặt hồ và sân đá kem phẳng, độ tương phản thấp, không vật thể nổi bật, không chữ, vì sẽ đặt logo lên trên. Phần dưới cùng 15% là đá lát mềm không chi tiết. KHÔNG có chữ, logo, khung viền, watermark.
```

### 2d. Công sở và Văn phòng: `load_bg_cong_so.png`
Tham chiếu: [nen_pho.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_pho.png), [nen_vpt_v3.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/nen_vpt_v3.png)
```
Dùng các ảnh đính kèm làm tham chiếu phong cách. Vẽ ảnh nền toàn cảnh khổ 21:9 ngang cho màn hình tải game: trung tâm thành phố Việt Nam hiện đại lúc nắng chiều vàng, nhìn từ trên cao, minh họa 3D hoạt hình như đồ chơi mô hình hoặc 3D sáng sủa. Hai bên trái phải có toà tháp kính cao tầng, toà nhà kiểu Pháp màu vàng, nhà phố nhiều màu, tuyến tàu điện trên cao, sông và cầu ở xa. VÙNG GIỮA ẢNH (40 đến 60% chiều ngang, 25 đến 85% chiều cao) phải THOÁNG: chỉ là quảng trường hoặc mái lát gạch xám nhạt phẳng, độ tương phản thấp, không vật thể nổi bật, không chữ, vì sẽ đặt logo lên trên. Phần dưới cùng 15% là đá lát mềm không chi tiết. KHÔNG có chữ, bảng hiệu có chữ, logo, khung viền, watermark.
```
