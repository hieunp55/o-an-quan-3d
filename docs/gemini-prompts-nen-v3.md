# Prompt ảnh nền v3: bàn cờ chạm hai mép ngang màn hình

## Ý tưởng
Bàn cờ (gồm hai nhà quan hai đầu) giờ rộng gần hết chiều ngang màn hình, nên **hai bên trái phải không còn chỗ cho cây đa, tre, ao sen nữa**. Cảnh đẹp phải dồn lên **dải trên** (đường chân trời) và xuống **dải dưới** (cỏ, hoa), còn cả dải giữa là một sân đất nện **trải liền từ mép trái sang mép phải**.

Bố cục theo chiều cao ảnh (tỉ lệ 16:9):
- 0% đến 30%: bầu trời, núi xa, ruộng lúa, lũy tre, mái nhà xa (chi tiết đẹp nằm ở đây).
- 30% đến 88%: **sân đất nện trống phẳng, trải hết bề ngang** (đây là chỗ đặt bàn cờ cùng 2 hàng nhà dân).
- 88% đến 100%: cỏ, hoa dại, ao sen nhỏ ở góc.
- Cây đa, tre, ao chỉ được xuất hiện ở **góc trên trái, góc trên phải và hai góc dưới**, không lấn vào dải giữa quá 6% chiều ngang.

## Prompt (đính kèm `nen_lang_v2.png` làm ảnh tham chiếu phong cách)
```
Ảnh nền 16:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình đất nặn, ánh nắng chiều vàng ấm, góc nhìn từ trên cao chếch khoảng 50 độ xuống một sân làng quê Bắc Bộ Việt Nam. Giữ đúng bảng màu, chất liệu và ánh sáng như ảnh đính kèm.

BỐ CỤC BẮT BUỘC (chiều cao ảnh chia theo phần trăm):
- 0 đến 30% phía trên: bầu trời chiều có mây và vài cánh cò, dãy núi xanh nhạt xa, cánh đồng lúa chín vàng chạy ngang, vài lũy tre và mái nhà ngói nhỏ ở xa. Đây là nơi tập trung chi tiết.
- 30 đến 88% ở giữa: MỘT sân đất nện nâu nhạt PHẲNG, TRẢI LIỀN TỪ MÉP TRÁI ĐẾN MÉP PHẢI của ảnh, xen vài mảng cỏ ngắn thưa, độ tương phản rất thấp, ánh sáng đều. Trong dải này TUYỆT ĐỐI không có cây, tre, nhà, hàng rào, đống rạ, ao, đá, người hay vật thể nào, kể cả sát hai mép trái và phải.
- 88 đến 100% phía dưới: cỏ xanh, hoa dại nhỏ, lá rụng. Ở góc dưới bên phải có thể có một góc ao sen nhỏ.
- Cây đa cổ thụ chỉ được xuất hiện ở góc TRÊN bên trái (tán lá che một phần bầu trời), một khóm tre cao chỉ ở góc TRÊN bên phải; gốc của chúng nằm trong 30% phía trên, không chạm vào dải sân giữa.
KHÔNG có: chữ, logo, khung viền, watermark, nhân vật.
```

## Kiểm tra trước khi gửi
Che dải từ 30% đến 88% chiều cao bằng một thanh ngang: phần bị che phải hoàn toàn trống từ mép trái sang mép phải. Tên file: `nen_lang_v3.png`.
