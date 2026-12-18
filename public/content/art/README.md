# Ảnh theme làng quê

Ảnh lấy từ chat Gemini "Làng Quê Chibi". Tên file theo `docs/gemini-prompts-lang-que.md` và `docs/gemini-prompts-bo-sung.md`. Tất cả là PNG.

| File | Mục | Nội dung | Ghi chú |
|---|---|---|---|
| `dan_nam.png` | A1 | Nông dân nam trẻ, nón lá, áo nâu | 2720x1530, bảng 3 góc nhìn chưa cắt, nền trắng |
| `dan_cu_ong.png` | A3 | Cụ ông râu bạc, khăn xếp, chống gậy | 2720x1530, bảng 3 góc chưa cắt, nền trắng |
| `dan_tre_em.png` | A4 | Bé trai tóc chỏm, cầm diều | 2720x1530, bảng 3 góc chưa cắt, nền trắng |
| `quan.png` | A5 | Quan mũ cánh chuồn, áo thụng đỏ | 2720x1530, bảng 3 góc chưa cắt, nền trắng |
| `dan_cu_ba.png` | thêm | Cụ bà, khăn vấn, áo nâu, váy đen | Không có tên trong danh sách A. Bảng 3 góc chưa cắt |
| `dan_be_gai.png` | thêm | Bé gái tóc búi, áo hồng, xách giỏ | Không có tên trong danh sách A. Bảng 3 góc chưa cắt |
| `nha_dan_ngoi.png` | B2 | Nhà ngói đỏ ba gian, tường vôi trắng | 2336x1752, nền trắng |
| `ban_co_top.png` | C1 | Sân chơi nhìn từ trên, 2 hàng 5 ô, 2 ô bán nguyệt | 2720x1530 |
| `nen_lang.png` | C2 | Toàn cảnh làng: cây đa, lũy tre, ao sen | 2720x1530 |
| `texture_gach_co.png` | C3 | Texture liền mạch gạch đỏ xen cỏ | 2048x2048. Gemini gộp gạch và cỏ vào một tấm, chưa có texture gỗ lim; thay cho `texture_gach`/`texture_co` |
| `logo.png` | D1 | Logo 'Ô ĂN QUAN', mái đình, quân chibi | 2048x2048, nền trong suốt (prompt ghi nền trắng). Chữ đúng dấu. Có vẻ còn dấu sao Gemini góc phải dưới |
| `khung_diem.png` | D2 | Khung gỗ chạm hoa văn, trong trống | 2336x1752, nền trong suốt. Còn dấu sao Gemini góc phải dưới |
| `nut.png` | D3 | 3 nút gỗ sơn son: bình thường, được chọn, bị khóa | 2720x1530, 3 nút chung một tấm chưa cắt. Chữ in sẵn trên nút (đúng dấu); nên dùng font trong game. Còn dấu sao Gemini |
| `icon_app.png` | D4 | Quan chibi trên nền trống đồng đỏ son | 2048x2048, cần thu về 1024x1024. Góc bo có nền trong suốt. Còn dấu sao Gemini |
| `feature_graphic.png` | D5 | Trẻ em và ông bà chơi ô ăn quan trước đình | 1024x500 đúng cỡ, nhưng viền mờ và nền trong suốt; Play Store cần ảnh không trong suốt. Còn dấu sao Gemini |
| `nha_dan_tranh.png` | B1 | Nhà tranh | 2048x2048, nền không trong suốt |
| `nha_quan.png` | B3 | Nhà quan | 2048x2048, nền không trong suốt |
| `texture_go_lim.png` | C3 | Texture gỗ lim | 2048x2048. Còn dấu sao Gemini thấy rõ |
| `kho_diem.png` | bổ sung | Rổ thóc và nồi gạo (kho điểm) | 2336x1752, hai món chung một tấm, nền không trong suốt |
| `cay_da.png` | bổ sung | Cây đa | 2048x2048, nền không trong suốt |
| `luy_tre.png` | bổ sung | Lũy tre | 2048x2048, nền không trong suốt |
| `hieu_ung.png` | bổ sung | Bộ hiệu ứng, lưới 3x2 | 2496x1664, chưa cắt, nền không trong suốt |
| `feature_graphic-v2.png` | D5 | Feature graphic bản mới | 1024x500, không trong suốt, đúng yêu cầu Play Store. Thêm -v2 vì đã có `feature_graphic.png` |
| `canh-lang-que.jpg` | ngoài A–D | Cảnh làng, hai bé chibi trên đường làng | 1752x2336, ảnh dọc |
| `canh-lang-que-vuon-rau.jpg` | ngoài A–D | Cảnh làng có vườn rau, hàng rào cây | 1752x2336, bản sửa của ảnh trên |

## Nền màn tải

Prompt trong `docs/gemini-prompts-nen-man-tai.md`, vẽ bằng Gemini ngày 18/12/2026. Chưa file nào đạt 3360x1440: Gemini chỉ xuất tối đa 3061x1312 (21:9). Tất cả còn dấu sao Gemini mờ ở góc phải dưới.

| File | Mục | Nội dung | Ghi chú |
|---|---|---|---|
| `load_bg.png` | 1 | Toàn cảnh trái sang phải: làng quê xưa, chợ huyện, phố, thành phố hiện đại | 3061x1312, lần vẽ thứ 2. Dải giữa gần như chỉ có mặt sông; mép trái dải (khoảng 38–44%) còn chạm chóp làng, mép phải (59–65%) chạm bờ kè |
| `load_bg_lang.png` | 2a | Làng quê: cây đa, lũy tre, ruộng lúa | 3061x1312. Giữa là ruộng lúa, còn hơi nhiều chi tiết; tán đa chạm mép phải dải giữa, đống rơm ở khoảng 33% |
| `load_bg_cho.png` | 2b | Chợ huyện, phố cổ, sông, cầu gỗ | 3061x1312, vẽ lại lần 2. Dải giữa là mặt sông và sân gạch; mép trái dải (35–40%) còn chạm một quán mái lá và hàng rào; sân gạch còn thấy rõ viên gạch |
| `load_bg_biet_phu.png` | 2c | Biệt thự ven hồ ngày nay | 3061x1312, vẽ lại lần 2. Dải giữa chỉ có mặt hồ và sân đá kem, đạt yêu cầu thoáng |
| `load_bg_cong_so.png` | 2d | Phố văn phòng, thành phố hiện đại | 3061x1312, vẽ lại lần 3. Dải giữa chỉ có bầu trời và quảng trường đá xám, toà nhà dồn sát hai mép |

## Biệt phủ: hoạt ảnh và gameplay

Prompt trong `docs/gemini-prompts-biet-phu-hoat-anh.md`, vẽ bằng Gemini (Nano Banana 3, 16:9, 2K) ngày 18/12/2026, prompt chép nguyên văn kèm ảnh tham chiếu ghi trong tài liệu. Cả 6 ảnh đạt ngay lần vẽ đầu, đúng 2720x1530, nền trắng, không chữ. Góc phải dưới gần như trắng hẳn, dấu sao Gemini nếu còn thì rất mờ.

| File | Mục | Nội dung | Ghi chú |
|---|---|---|---|
| `bp_xe_golf_do.png` | 1 | Xe golf thân kem, sọc và mái đỏ, chủ nhà áo gi-lê kem cầm lái | Bảng 3 góc (trước, hông quay phải, sau), bánh xe cùng một đường. Tham chiếu: `bp_dan_quan_gia.png`, `bp_ban.png` |
| `bp_xe_golf_xanh.png` | 2 | Xe golf như bản đỏ, sọc và mái xanh, chủ nhà quàng khăn xanh | Vẽ lại từ `bp_xe_golf_do.png`, giữ nguyên tư thế và bố cục |
| `bp_chu_nha_do.png` | 3 | Chủ nhà khoảng 50 tuổi, vest kem, gi-lê và khăn túi ngực đỏ, ghim vàng | Bảng 3 góc, chân cùng một đường. Gi-lê đỏ hơi sẫm. Tham chiếu: `bp_dan_quan_gia.png`, `bp_quan.png` |
| `bp_chu_nha_xanh.png` | 4 | Chủ nhà như bản đỏ, gi-lê và khăn túi ngực xanh | Vẽ lại từ `bp_chu_nha_do.png` |
| `fx_lap_lanh_vang.png` | 5 | 4 hiệu ứng vàng: sao 4 cánh, cụm 5 ngôi sao, vòng lấp lánh, mấy đồng xu | 4 món chung một tấm chưa cắt. Tham chiếu phong cách: `dan_nam.png` |
| `bp_bieu_tuong.png` | 6 | 4 huy hiệu tròn viền kem, chỉ vàng: bể bơi, vườn hoa, nhà kính, két sắt | 4 món chung một tấm chưa cắt. Mặt số két sắt chỉ có vạch, không số |

## Văn phòng: sự kiện và đồ cầm tay

Prompt trong `docs/gemini-prompts-van-phong-su-kien.md`, vẽ bằng Gemini (Nano Banana 3, style golden_hour_anime, 16:9, 2K) ngày 18/12/2026 trên nền hồng sen `#FF00FF`, rồi tách nền thành PNG trong suốt thật (cách tách ghi trong tài liệu prompt). Gemini xuất ảnh RGB không có kênh alpha, nên nền trong suốt là do tách sau. Đã xoá dấu sao Gemini cùng nền.

| File | Mục | Nội dung | Ghi chú |
|---|---|---|---|
| `vp_bieu_tuong.png` | 1 | 4 huy hiệu tròn viền vàng: cúp điện, deadline, hộp phạt, thăng chức | 2720x1530, nền trong suốt, đạt ngay lần đầu. 4 huy hiệu cùng cỡ 582x582, cách đều 646 px (x = 100, 746, 1392, 2038; y = 474). Hộp phạt đứng trên mảng cỏ nhỏ trong huy hiệu. Tham chiếu: `bp_bieu_tuong.png` |
| `vp_tai_lieu.png` | 2 | 4 đồ nhân viên cầm: xấp giấy kẹp ghim, kẹp hồ sơ có dấu tick xanh, laptop mini, ly cà phê và tờ giấy | 2720x1530, nền trong suốt, một lần vẽ. 4 món cao gần bằng nhau (khoảng 480–525 px), tâm cách đều; kẹp hồ sơ hẹp hơn 3 món kia. Lỗ ghim và lỗ kẹp cũng trong suốt. Tham chiếu: `cs_dan_nhan_vien_nam.png` |
| `vp_bien_hop.png` | 3 | Biển thông báo Họp giao ban trống: nền navy, khung vàng, kẹp vàng ở giữa mép trên | 2720x1530, nền trong suốt, đạt ngay lần đầu. Bảng 2300x782 (khoảng 2,9:1), từ x = 210 đến 2509, y = 358 đến 1139; lòng bảng trống hoàn toàn. Có 4 ốc vàng ở 4 góc (prompt xin 2). Tham chiếu: `bp_bieu_tuong.png` |

## Logo mới: xưa, nay, vũ trụ

Prompt trong `docs/gemini-prompts-logo-xua-nay-vu-tru.md`, vẽ bằng Gemini (Nano Banana 3, style golden_hour_anime, 2K) ngày 18/12/2026 trên nền hồng sen `#FF00FF`, rồi tách nền thành PNG trong suốt thật. Đã xoá dấu sao Gemini cùng nền.

| File | Mục | Nội dung | Ghi chú |
|---|---|---|---|
| `logo_v2.png` | 1 | Logo "Ô ĂN QUAN" vàng bóng, huy hiệu 3D xanh; dưới là đình làng và quân Quan đội mũ vàng, giữa là nhà phố và cao ốc kính, trên là trời đêm với trăng khuyết, hành tinh có vành và vòng sáng vàng | 2048x2048, nền trong suốt, đạt ngay lần đầu. Chữ đúng dấu (mũ trên Ô, dấu á trên Ă). Có cây đa thay cho hàng tre. Tham chiếu: `logo.png`, `quan.png`, `nha_quan.png` |
| `icon_app_v2.png` | 2 | Biểu tượng vuông bo góc viền vàng, không chữ: quân Quan trước đình làng, nhà phố, cao ốc, trời đêm có trăng và hành tinh | 2048x2048, đạt ngay lần đầu. Hình vuông bo góc chiếm từ x, y = 145 đến 1903; ngoài góc bo trong suốt. Tham chiếu: `logo_v2.png`, `icon_app.png` |
| `logo_ngang.png` | 3 | Logo ngang: huy hiệu tròn (quân Quan, mái đình, cao ốc, trăng, hành tinh) bên trái, chữ "Ô ĂN QUAN" và huy hiệu 3D bên phải | 2720x1530, nền trong suốt, đạt ngay lần đầu. Phần hình từ x = 263 đến 2455, y = 380 đến 1151 (khoảng 2,8:1). Tham chiếu: `logo_v2.png` |

## Còn thiếu
Chưa có trong chat Gemini: A2 `dan_nu.png` (prompt có nhưng Gemini không ra ảnh), `o_dan_top.png`, `huong_ten.png`, bộ nút trống không chữ.
