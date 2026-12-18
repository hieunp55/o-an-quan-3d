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

Prompt trong `docs/gemini-prompts-nen-man-tai.md`, vẽ bằng Gemini ngày 18/12/2026. Chưa file nào đạt 3360x1440: Gemini chỉ xuất 3061x1312 (21:9), có lần chỉ 1493x640. Tất cả còn dấu sao Gemini mờ ở góc phải dưới.

| File | Mục | Nội dung | Ghi chú |
|---|---|---|---|
| `load_bg.png` | 1 | Toàn cảnh trái sang phải: làng quê xưa, chợ huyện, phố, thành phố hiện đại | 3061x1312, lần vẽ thứ 2. Dải giữa gần như chỉ có mặt sông; mép trái dải (khoảng 38–44%) còn chạm chóp làng, mép phải (59–65%) chạm bờ kè |
| `load_bg_lang.png` | 2a | Làng quê: cây đa, lũy tre, ruộng lúa | 3061x1312. Giữa là ruộng lúa, còn hơi nhiều chi tiết; tán đa chạm mép phải dải giữa, đống rơm ở khoảng 33% |
| `load_bg_cho.png` | 2b | Chợ huyện, phố cổ, sông, cầu gỗ | 3061x1312. Hàng quán và thuyền lấn phần trên dải giữa (25–35% chiều cao); sân gạch còn vân gạch. Gemini có một bản 1493x640 sạch hơn nhưng nhỏ |
| `load_bg_biet_phu.png` | 2c | Biệt thự ven hồ ngày nay | 1493x640, nhỏ (Gemini không ra bản lớn hơn). Giữa là mặt hồ và sân đá kem, đạt yêu cầu thoáng |
| `load_bg_cong_so.png` | 2d | Phố văn phòng, thành phố hiện đại | 3061x1312, lần vẽ thứ 2. Hai bên đã đẩy ra mép, nhưng thành phố xa vẫn lấn phần trên dải giữa (đến khoảng 37% chiều cao) |

## Còn thiếu
Chưa có trong chat Gemini: A2 `dan_nu.png` (prompt có nhưng Gemini không ra ảnh), `o_dan_top.png`, `huong_ten.png`, bộ nút trống không chữ.
