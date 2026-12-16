# Prompt bổ sung – ảnh còn thiếu cho theme Làng quê

Đối chiếu ngày 16/12/2026 giữa `public/content/art/` và `docs/gemini-prompts-lang-que.md`.

## Tình trạng
| Mục | Trạng thái |
|---|---|
| A1 dân nam, A3 cụ ông, A4 trẻ em, A5 quan | Đủ. Có thêm cụ bà và bé gái ngoài danh sách |
| A2 dân nữ (người lớn) | **Thiếu**: có cụ bà và bé gái nhưng chưa có cô gái trẻ áo tứ thân |
| B1 nhà tranh | **Thiếu** |
| B2 nhà ngói | Đủ (đẹp) |
| B3 nhà quan / đình | **Thiếu, quan trọng nhất** vì là ô quan của bàn cờ |
| C1 bàn cờ, C2 phông, C3 texture gạch + cỏ | Đủ. Chưa có texture gỗ lim |
| D1–D5 UI | Đủ, nhưng cần sửa nhỏ (xem mục 3) |

## Cách dùng
1. Với mỗi prompt, **đính kèm ảnh tham chiếu** được nêu cuối prompt (đã có trong repo), và dán câu: "Giữ đúng phong cách, chất liệu đất nặn, bảng màu và độ chi tiết như ảnh đính kèm."
2. Dán trước mỗi prompt **KHỐI PHONG CÁCH** bên dưới.
3. Tạo 4 lần, chọn ảnh tốt nhất, đặt tên file theo mã trong ngoặc rồi đẩy vào `public/content/art/`.

```
KHỐI PHONG CÁCH: ảnh render 3D hoạt hình chibi dễ thương như đồ chơi bằng đất nặn, bề mặt mịn có chút vân tay, màu ấm tươi sáng, ánh sáng dịu từ phía trên bên trái, bóng đổ mềm, độ chi tiết vừa phải nhưng tinh xảo. Bối cảnh làng quê Bắc Bộ Việt Nam xưa. Nền trắng tinh, không chữ, không logo, không watermark, không viền.
```

## 1. Ảnh thiếu

### A2. Dân nữ (`dan_nu.png`)
```
[KHỐI PHONG CÁCH] Bảng nhân vật (character sheet) ngang, tỉ lệ 16:9, gồm 3 góc nhìn của cùng một nhân vật đứng cạnh nhau: chính diện, nghiêng 3/4, và phía sau. Nhân vật chibi (tỉ lệ khoảng 3 đầu rưỡi): cô gái trẻ làng quê, tóc đen búi thấp gọn, đội nón quai thao hoặc khăn mỏ quạ nâu, mặc áo tứ thân màu nâu đất để hở yếm đỏ, váy đen dài ngang bắp chân, dây lưng lụa xanh, chân đất hoặc đi dép rơm, tay xách một chiếc giỏ mây nhỏ, mỉm cười hiền. Tư thế đứng thẳng tự nhiên, hai tay hơi buông (A-pose), toàn thân, nền trắng trơn, ba góc nhìn cao bằng nhau.
```
Ảnh tham chiếu: `dan_nam.png`, `dan_cu_ba.png`.

### B1. Nhà dân mái tranh (`nha_dan_tranh.png`)
```
[KHỐI PHONG CÁCH] Một mô hình nhỏ (diorama) nhìn từ trên xuống góc 3/4, giống phong cách ảnh đính kèm: căn nhà nông dân nghèo mái tranh dày vàng rơm có chổm rơm, tường đất trộn rơm màu nâu vàng, cửa phên tre, một cửa sổ nhỏ, cột tre. Phía trước có sân đất nện nhỏ, chum nước, ống nước bằng gáo dừa, bó củi, cái rổ tre và giàn mướp có hoa vàng bên hông. Hàng rào tre thấp ở hai bên. Toàn bộ đặt trên một mảnh đế đất nặn bo tròn góc, cạnh đế có rêu và cỏ nhỏ. Kích thước đế vuông gần như nhà ngói. Nền trắng trơn.
```
Ảnh tham chiếu: `nha_dan_ngoi.png`.

### B3. Nhà quan / đình làng (`nha_quan.png`)
```
[KHỐI PHONG CÁCH] Một mô hình nhỏ (diorama) nhìn từ trên xuống góc 3/4, giống phong cách ảnh đính kèm, nhưng lớn và trang trọng hơn nhiều: ngôi đình/phủ quan lớn ba gian hai chái, mái ngói mũi hài đỏ nâu cong mềm với bốn đầu đao cong vút, đỉnh nóc có lưỡng long chầu nguyệt bằng gốm, hệ cột gỗ lim tròn sơn son thếp vàng, cửa bức bàn gỗ chạm khắc, hoành phi câu đối vàng trên nền đỏ (chữ trang trí, không cần đọc được), bậc thềm đá xanh ba cấp, sân rộng lát gạch Bát Tràng đỏ, hai bên có lư hương đồng, cặp sư tử đá nhỏ, cây đa non. Có thêm cổng tam quan nhỏ phía trước. Đặt trên đế đất nặn bo tròn góc, rộng gấp khoảng 2 lần nhà dân. Khí chất uy nghi nhưng vẫn dễ thương. Nền trắng trơn.
```
Ảnh tham chiếu: `nha_dan_ngoi.png`, `quan.png`.

### C3b. Texture gỗ lim (`texture_go_lim.png`)
```
[KHỐI PHONG CÁCH] Texture gỗ lim nâu đỏ sẫm liền mạch (seamless, tileable), nhìn thẳng từ trên xuống, ván gỗ ghép ngang rộng đều nhau, vân gỗ rõ, vài đường nối và đinh gỗ nhỏ, hơi bóng mờ. Vuông 1:1, 2048x2048, không có viền, không có vật thể khác.
```

## 2. Ảnh nên có thêm (để game đẹp và rõ)
| Mã | Mục đích |
|---|---|
| `kho_diem.png` | Kho điểm của mỗi người chơi (nơi để quân bị ăn) |
| `o_dan_top.png` (+ `_chon`, `_an`, `_khoa`, `o_quan_top.png`) | Mặt ô dân và ô quan nhìn từ trên, kèm các trạng thái chọn/bị ăn/khóa |
| `huong_ten.png` | Mũi tên chọn hướng trái/phải |
| `cay_da.png`, `luy_tre.png` | Trang trí quanh bàn |
| `hieu_ung.png` | Hiệu ứng ăn quan, thắng cuộc |

### Kho điểm (`kho_diem.png`)
```
[KHỐI PHONG CÁCH] Hai vật phẩm đặt cạnh nhau trên nền trắng: một chiếc rổ tre đầy thóc vàng và một cái thúng/nồi đất nung đầy gạo, nhìn 3/4 từ trên xuống. Vật thể độc lập, phong cách đất nặn.
```
### Ô dân nhìn từ trên (`o_dan_top.png`) và ô quan nhìn từ trên (`o_quan_top.png`)
Dùng làm mặt ô để người chơi chọn và để quân đứng lên. Cần nền trong suốt hoặc trắng để cắt, nhìn **thẳng từ trên xuống 90 độ**, không phối cảnh.
```
[KHỐI PHONG CÁCH] Ảnh nhìn thẳng từ trên xuống (top-down, không phối cảnh) của MỘT ô sân vuông 1:1 dùng làm ô cờ: mặt sân lát gạch đỏ xếp so le giống ảnh đính kèm, viền xung quanh bằng đá xám và gạch đỏ xen kẽ, góc có đá vuông nổi, có một chút rêu và cỏ nhỏ ở khe gạch. Phần giữa ô để trống, phẳng, đủ chỗ cho khoảng 10 nhân vật nhỏ đứng. Chiếm gần hết khung, bo tròn góc rất nhẹ, nền trắng trơn bên ngoài viền, không bóng đổ ra ngoài, không nhân vật.
```
Làm thêm 3 biến thể cùng bố cục, đặt tên theo trạng thái:
- `o_dan_top_chon.png`: giống trên nhưng viền phát sáng vàng ấm, hơi nổi lên (ô đang được chọn).
- `o_dan_top_an.png`: giống trên nhưng viền đỏ son phát sáng nhẹ (ô vừa bị ăn).
- `o_dan_top_khoa.png`: giống trên nhưng phủ màu xám nhạt, mờ đi (ô trống hoặc không được chọn).
```
[KHỐI PHONG CÁCH] Ảnh nhìn thẳng từ trên xuống (không phối cảnh) của MỘT ô quan hình bán nguyệt (nửa hình tròn, cạnh thẳng ở một bên), kích thước khoảng 1 x 2 (cao gấp đôi rộng), lát gạch đỏ xếp theo hình nan quạt tỏa ra từ cạnh thẳng, viền đá xám và gạch đỏ xen kẽ giống ảnh đính kèm, phần giữa có một vòng hoa văn trống đồng vàng nhạt đặt đúng chính giữa, đủ chỗ cho một quan lớn đứng. Nền trắng trơn bên ngoài viền, không nhân vật.
```
Ảnh tham chiếu: `ban_co_top.png`, `texture_gach_co.png`. Nếu Gemini vẽ ô bị lệch, bạn có thể cắt từng ô trực tiếp từ `ban_co_top.png`, mình sẽ làm việc đó bằng code nếu cần.

### Mũi tên hướng (`huong_ten.png`)
```
[KHỐI PHONG CÁCH] Bộ hai mũi tên chỉ hướng trái và phải, mỗi cái là một tấm biển gỗ sơn son hình mũi tên có viền vàng, nổi khối như đồ chơi đất nặn, bên cạnh mỗi cái có một lá tre nhỏ. Hai mũi tên đặt cạnh nhau, nền trắng.
```
### Cây đa và lũy tre (`cay_da.png`)
```
[KHỐI PHONG CÁCH] Một cây đa cổ thụ nhỏ với tán lá xanh đậm tròn, rễ phụ buông, gốc có miếu nhỏ và đá, đặt trên đế đất nặn nhỏ, nhìn 3/4 từ trên xuống, nền trắng. Làm thêm một bụi tre xanh trên đế riêng (`luy_tre.png`).
```
### Hiệu ứng (`hieu_ung.png`)
```
Bộ biểu tượng hiệu ứng 2D vẽ kiểu hoạt hình, nền trắng, xếp lưới 3x2: vòng sáng vàng khi ăn quan, pháo hoa nhỏ, các đồng tiền vàng bay, ngôi sao lấp lánh, cánh hoa đào rơi, đám bụi khi rải quân. Mỗi biểu tượng tách riêng, đều nhau.
```

## 3. Sửa các ảnh đã có
- **Dấu sao Gemini** ở góc phải dưới nhiều ảnh (logo, khung điểm, nút, icon, feature graphic, ban_co_top): mình sẽ cắt/làm sạch bằng code, bạn không cần vẽ lại.
- **`feature_graphic.png`**: Play Store cần ảnh 1024x500 **không trong suốt**, hiện viền mờ. Nếu muốn ảnh đẹp hơn, dùng prompt:
```
Ảnh bìa ngang tỉ lệ 2,048:1 (1024x500), nền đặc kín hết khung, không trong suốt, không viền. Cảnh sân đình làng quê lúc hoàng hôn ấm, ông bà và trẻ em chibi đang ngồi quanh bàn ô ăn quan, nền sau là mái đình, cây đa và đồng lúa. Bên trái chừa khoảng trống để đặt logo. Phong cách đất nặn như ảnh đính kèm.
```
Ảnh tham chiếu: `feature_graphic.png`, `logo.png`.
- **`nut.png`** có chữ in sẵn trên nút: dùng font trong game thì nên vẽ lại nút trống bằng prompt "ba nút gỗ sơn son để trống, không chữ".
