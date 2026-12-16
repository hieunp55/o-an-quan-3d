# Prompt vẽ lại 2 ô nhà quan (theme Làng quê)

## Mục tiêu
Bỏ cách ghép 2 ô dân thành ô quan. Mỗi ô quan là **một sân gạch riêng, có ngôi nhà quan đứng ngay trên sân**, nằm gọn trong phần ô của nó, **không tràn ra ngoài** để bàn cờ không đè lên chi tiết nền (cây đa, ao sen, tre) ở hai bên.

Ô quan trái và ô quan phải **giống hệt nhau, đối xứng**. Bạn chỉ cần vẽ **một** ảnh, mình lật gương cho ô còn lại.

## Cách làm: vẽ 2 ảnh rồi ghép (khuyên dùng)
Vẽ tách sân và nhà để mình đặt khớp với bàn cờ, quân đứng lên sân đúng chỗ, xoay camera không bị lệch.

### Ảnh 1. Sân ô quan nhìn từ trên xuống (`o_quan_san.png`)
Đính kèm ảnh tham chiếu: `o_dan_top.png` (giữ đúng màu gạch, viền đá, rêu) và `ban_co_top.png`.
```
Ảnh nhìn THẲNG từ trên xuống (top-down 90 độ, không phối cảnh), phong cách đất nặn 3D hoạt hình như ảnh đính kèm. MỘT ô sân hình chữ nhật đứng, tỉ lệ rộng : cao = 5 : 8 (ví dụ 1280 x 2048), lát gạch đỏ xếp so le, viền đá xám xen gạch đỏ, rêu và cỏ nhỏ ở khe và góc, giống hệt chất liệu và màu của ô dân đính kèm.
BỐ CỤC: bên trái của ô là một nền bệ đá xanh chữ nhật cao hơn sân một bậc, rộng khoảng 30% chiều ngang, chạy suốt chiều cao ô, có hai bậc thềm đá bước từ bệ xuống sân (đây là chỗ đặt ngôi nhà quan). Phần còn lại 70% bên phải là sân gạch phẳng, ở giữa có một hoa văn trống đồng vàng nhạt hình tròn vừa phải, xung quanh để trống phẳng cho nhân vật đứng. Không có nhân vật, không có nhà, không có vật thể nào khác. Nền ngoài viền trắng trơn, bo tròn góc rất nhẹ, viền đá bao kín cả 4 cạnh.
```

### Ảnh 2. Ngôi nhà quan đứng riêng (`nha_quan_roi.png`)
Đính kèm: `nha_quan.png` (giữ đúng kiểu mái, cột son), và ảnh 1 vừa vẽ.
```
Phong cách đất nặn 3D hoạt hình giống ảnh đính kèm. CHỈ một ngôi đình/nhà quan, đứng trên một bệ đá xanh chữ nhật thấp (đúng bệ trong ảnh sân đính kèm), KHÔNG có sân gạch rộng, KHÔNG có đế đất, không có cây, không có hàng rào, không có tiểu cảnh. Nhìn từ phía trước, hơi chếch từ trên xuống khoảng 50 độ (giống góc nhìn của game). Mặt chính của nhà quay về phía bên PHẢI của ảnh (ta thấy mặt bên trái của nhà rõ và một phần mặt chính), mái ngói cong có đầu đao và lưỡng long chầu nguyệt, cột gỗ lim sơn son, cửa bức bàn chạm khắc, hoành phi vàng, lư hương đồng đặt trước bậc thềm. Nhà dài, hẹp: chiều dài nhà gấp khoảng 1,6 lần chiều sâu. Nền trắng trơn, bóng đổ rất nhẹ sát bệ.
```

## Phương án gộp (nếu muốn thử): một ảnh duy nhất (`o_quan_nha.png`)
```
Phong cách đất nặn 3D hoạt hình như ảnh đính kèm, nhìn từ trên xuống chếch khoảng 50 độ (giống góc camera game). MỘT ô quan: nền sân gạch đỏ chữ nhật đứng, tỉ lệ rộng : sâu = 5 : 8 trong mặt phẳng, viền đá xám xen gạch đỏ như ô dân đính kèm. Ở cạnh BÊN TRÁI của sân có ngôi nhà quan nhỏ gọn, mặt chính quay sang phải, đứng trên bệ đá; nhà chỉ chiếm 30% chiều rộng sân. 70% sân còn lại để trống hoàn toàn, chỉ có hoa văn trống đồng vàng nhạt ở giữa, KHÔNG có cây, hồ nước, hàng rào hay nhân vật. Không có đế đất bao quanh; chỉ có sân và nhà. Nền trắng trơn.
```
Phương án này đẹp nhưng khó khớp vị trí quân đứng. Mình khuyên dùng 2 ảnh tách.

## Kiểm tra trước khi gửi
1. Ảnh sân: viền đá kín cả 4 cạnh, không có nhà hay bóng đổ vào sân.
2. Ảnh nhà: không có sân hay đế đất thừa, mặt chính quay về bên phải.
3. Màu gạch ở hai ảnh giống `o_dan_top.png`.
Tên file: `o_quan_san.png`, `nha_quan_roi.png` (hoặc `o_quan_nha.png`).
