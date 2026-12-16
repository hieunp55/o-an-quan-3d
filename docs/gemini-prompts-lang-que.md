# Prompt vẽ ảnh bằng Gemini – Theme Làng quê (Ô ăn quan 3D)

## Cách dùng (đọc trước)
1. Dán **KHỐI PHONG CÁCH CHUNG** vào đầu MỌI prompt để các ảnh đồng bộ nhau.
2. Mỗi ảnh tạo 4–6 lần, chọn ảnh đẹp nhất. Nếu Gemini cho phép, đính ảnh đã chọn vào prompt sau và ghi "giữ đúng phong cách và nhân vật như ảnh đính kèm".
3. Nhân vật và nhà cần **nền trắng trơn** (dễ cắt nền) và **góc nhìn cố định** để chuyển ảnh thành model 3D bằng Meshy / Tripo / Hunyuan3D, sau đó chỉnh trong Blender.
4. Đặt tên file đúng theo mã trong ngoặc (ví dụ `dan_nam.png`) rồi gửi lại vào thread này.

## KHỐI PHONG CÁCH CHUNG
```
Phong cách: nhân vật 3D hoạt hình chibi dễ thương (tỉ lệ đầu to, thân nhỏ, khoảng 3 đầu rưỡi), chất liệu như đồ chơi đất nặn mềm, bề mặt mịn, màu ấm, tươi sáng, ánh sáng dịu, bóng mềm, độ chi tiết vừa phải, phong cách giống phim hoạt hình 3D gia đình. Chủ đề: làng quê Bắc Bộ Việt Nam xưa. Không chữ, không logo, không watermark.
```

## A. Nhân vật (nền trắng trơn)
**A1. Dân làng nam (`dan_nam.png`)**
```
[KHỐI PHONG CÁCH CHUNG] Nhân vật chibi: nông dân nam trẻ, đội nón lá, áo nâu bạc phếch, quần lửng, chân đất, đang mỉm cười. Hiển thị toàn thân, đứng thẳng tư thế tự nhiên với hai tay hơi xuống (A-pose), nhìn chính diện, nền trắng trơn, chiều cao đầy khung hình. Sau đó vẽ thêm một ảnh nhìn nghiêng và một ảnh nhìn từ phía sau cùng nhân vật, sắp thành một bảng nhân vật (character sheet) ngang.
```
**A2. Dân làng nữ (`dan_nu.png`)** – như A1 nhưng: "cô gái trẻ mặc áo tứ thân nâu, váy đen, yếm đỏ, khăn mỏ quạ hoặc nón quai thao, tóc búi".
**A3. Cụ ông (`dan_cu_ong.png`)** – "cụ ông râu bạc, khăn xếp, áo dài nâu, chống gậy".
**A4. Trẻ em (`dan_tre_em.png`)** – "bé trai tóc chỏm, mặc yếm/áo bà ba nhỏ, chân đất, tay cầm diều".
**A5. Quan (`quan.png`)**
```
[KHỐI PHONG CÁCH CHUNG] Nhân vật chibi: vị quan làng/quan huyện uy nghiêm nhưng dễ thương, đội mũ cánh chuồn đen, mặc áo thụng đỏ thêu hoa văn vàng, đai ngọc, hia đen, râu ba chòm, dáng đứng oai vệ. Lớn hơn dân làng khoảng 1,5 lần. Toàn thân, nhìn chính diện (A-pose), nền trắng trơn; thêm ảnh nhìn nghiêng và từ phía sau như bảng nhân vật.
```

## B. Nhà (nền trắng trơn, góc nhìn 3/4 từ trên xuống 45 độ)
**B1. Nhà dân mái tranh (`nha_dan_tranh.png`)**
```
[KHỐI PHONG CÁCH CHUNG] Một căn nhà dân làng quê nhỏ xinh: tường đất trộn rơm, mái tranh dày, cửa gỗ, có sân gạch nhỏ phía trước, một chum nước, vài chậu hoa. Vật thể độc lập, nhìn 3/4 từ trên xuống, nền trắng trơn, không cảnh nền xung quanh.
```
**B2. Nhà dân mái ngói (`nha_dan_ngoi.png`)** – "nhà ngói đỏ ba gian, tường vôi trắng, cổng gạch nhỏ, giàn thiên lý".
**B3. Nhà quan / đình làng to đẹp (`nha_quan.png`)**
```
[KHỐI PHONG CÁCH CHUNG] Ngôi đình làng/phủ quan to đẹp, mái ngói cong mềm mại với đầu đao, cột gỗ lim sơn son, trang trí rồng và hoa văn vàng, bậc thềm đá, sân rộng lát gạch Bát Tràng, hai bên có cây đa nhỏ và lư hương. Lớn hơn nhà dân khoảng 2 lần, đầy khí chất trang trọng. Vật thể độc lập, nhìn 3/4 từ trên xuống, nền trắng trơn.
```

## C. Bàn chơi và cảnh
**C1. Bàn cờ nhìn từ trên xuống (`ban_co_top.png`)**
```
[KHỐI PHONG CÁCH CHUNG] Ảnh nhìn thẳng từ trên xuống (top-down) của sân làng hình chữ nhật dài, chia 10 ô vuông bằng nhau thành 2 hàng 5 ô, lát gạch đỏ/đất nện, viền gạch rõ; hai đầu mỗi bên là một ô lớn hình bán nguyệt. Mỗi ô là một khoảng sân nhỏ có viền đá. Không có nhân vật, không có nhà. Trục đối xứng rõ, nền ngoài là cỏ.
```
**C2. Phông cảnh làng (`nen_lang.png`)**
```
[KHỐI PHONG CÁCH CHUNG] Toàn cảnh làng quê Việt Nam lúc nắng đẹp buổi chiều, cánh đồng lúa xanh vàng, cây đa, lũy tre, ao sen, núi xa mờ, trời xanh mây trắng. Bố cục ngang, vùng giữa trống nhẹ để đặt bàn cờ, độ chi tiết thấp ở phía xa.
```
**C3. Họa tiết bàn cờ (`texture_gach.png`, `texture_go.png`, `texture_co.png`)** – "texture liền mạch (seamless, tileable) gạch đỏ / gỗ lim / cỏ, nhìn từ trên xuống, phong cách vẽ tay hoạt hình".

## D. UI (nền trong suốt nếu có thể)
- **D1. Logo (`logo.png`)**: "Logo game 'Ô ĂN QUAN' viết chữ thư pháp Việt, bên trên là mái đình cong, các quân chibi bên dưới, màu đỏ son và vàng, nền trắng." (Nên tự dùng font cho chữ trong game; Gemini hay sai dấu tiếng Việt, hãy kiểm tra kỹ.)
- **D2. Khung bảng điểm (`khung_diem.png`)**: "Khung viền gỗ chạm hoa văn, bên trong trống, nền trắng".
- **D3. Nút bấm (`nut.png`)**: "Bộ 3 nút bấm bằng gỗ sơn son: bình thường, được chọn, bị khóa".
- **D4. Biểu tượng ứng dụng (`icon_app.png`)**: "Biểu tượng ứng dụng vuông 1024x1024, nhân vật quan chibi mỉm cười ở giữa, nền đỏ son hoa văn trống đồng, viền bo tròn nhẹ".
- **D5. Ảnh cửa hàng Play Store (`feature_graphic.png`)**: "1024x500, cảnh làng quê với các nhân vật chibi đang chơi ô ăn quan trên sân đình".

## E. Mẹo cho "gắn mặt thật" (tính năng sau)
Mỗi nhân vật cần phần mặt phẳng, nhìn chính diện, để dễ gắn ảnh khuôn mặt thật. Có thể tạo thêm biến thể "mặt trống": thêm câu `Khuôn mặt để trống, màu da trơn, không mắt mũi miệng` vào prompt A1–A5, rồi ảnh khuôn mặt thật sẽ được xử lý thành hình chibi hoặc dán lên (cần sự đồng ý của người trong ảnh).

## F. Các theme sau (làm khi xong làng quê)
Dùng lại bộ khung A–D, chỉ đổi nội dung: **Biệt phủ** (đại gia mặc vest, biệt thự trắng, cổng vàng, hồ bơi), **Công sở** (nhân viên văn phòng, ô làm việc, phòng giám đốc kính).
