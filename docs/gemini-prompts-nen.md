# Prompt thiết kế ảnh nền cho bàn cờ (theme Làng quê)

## Vì sao cần ảnh nền mới
Ảnh nền hiện tại (`nen_lang.png`) có nhiều thứ ngay vùng giữa: nhà, cây đa lớn, đường đất. Khi bàn cờ đặt lên thì vừa che mất cảnh đẹp vừa bị rối. Ảnh nền mới cần **để trống vùng giữa** (sân đất phẳng, nhẹ) và dồn cảnh đẹp ra **bốn rìa**, để bàn cờ nằm giữa mà không che gì.

## Thông số ảnh
- Tỉ lệ **16:9 ngang**, 3840 x 2160 (tối thiểu 2560 x 1440). Gemini hay trả ảnh nhỏ hơn, không sao, mình sẽ co giãn.
- Góc nhìn: **nhìn từ trên cao xuống chếch khoảng 50 độ** (giống góc camera trong game), thấy một chút đường chân trời ở phía trên.
- Phong cách: giống `nen_lang.png` (ảnh minh họa 3D hoạt hình đất nặn, ánh chiều vàng ấm). Hãy đính kèm `nen_lang.png` và `ban_co_top.png` làm ảnh tham chiếu.
- Vùng giữa (khoảng **70% chiều ngang x 55% chiều cao**, từ x 15 đến 85 phần trăm, từ y 28 đến 85 phần trăm) phải: phẳng, một màu đất nện nâu nhạt xen cỏ ngắn thưa, độ tương phản thấp, **không có vật thể, bóng đổ lớn, đường nét, nhà, người, cây** (để bàn cờ không bị rối và không che mất cảnh).

## Prompt chính (dán nguyên)
```
Ảnh nền 16:9 ngang cho game bàn cờ, phong cách minh họa 3D hoạt hình đất nặn như ảnh đính kèm, ánh nắng chiều vàng ấm dịu, góc nhìn từ trên cao chếch khoảng 50 độ xuống một sân làng quê Bắc Bộ Việt Nam.

BỐ CỤC BẮT BUỘC:
- Vùng giữa ảnh (khoảng 70% chiều ngang và 55% chiều cao) là một khoảng sân đất nện nâu nhạt phẳng, xen cỏ ngắn thưa, ánh sáng đều, độ tương phản thấp, TUYỆT ĐỐI trống: không nhà, không cây, không người, không vật dụng, không bóng đổ lớn, không đường đi cắt ngang.
- Dải trên cùng (khoảng 20% chiều cao): đường chân trời xa với cánh đồng lúa chín vàng, lũy tre mờ xa, vài dãy núi xanh nhạt, bầu trời chiều có mây, vài cánh cò bay.
- Rìa trái: một cây đa cổ thụ rễ buông và tán lá rộng ở sát mép trái, chiếm không quá 15% chiều ngang; dưới gốc có bụi rạ và hàng rào tre thấp.
- Rìa phải: một khóm tre xanh cao ở sát mép phải, chiếm không quá 15% chiều ngang, phía dưới có ao sen nhỏ.
- Dải dưới cùng (khoảng 12% chiều cao): cỏ xanh, vài bụi hoa dại, lá rơi, mờ nhẹ.
- Cảnh càng ra rìa càng chi tiết, càng vào giữa càng đơn giản và tối giản.
KHÔNG có: nhà cửa, người, chữ, logo, watermark, khung viền, vật thể nào ở vùng giữa.
```

## Biến thể (làm sau khi có ảnh chính)
Thêm đoạn sau vào cuối prompt chính để tạo các bản thời điểm khác nhau, mình dùng cho hiệu ứng đổi thời gian trong game:
- **Hoàng hôn:** "Bầu trời hoàng hôn cam tím, ánh sáng ấm đỏ, đèn lồng nhỏ treo ở rìa trái và phải."
- **Ban đêm lễ hội:** "Ban đêm có trăng rằm, đom đóm bay, hai dãy đèn lồng đỏ ở rìa trái và phải, vùng giữa vẫn sáng đều bằng ánh trăng và hoàn toàn trống."
- **Mùa xuân:** "Hoa đào hồng và hoa mai vàng ở rìa trái và phải, vùng giữa vẫn trống."

## Kiểm tra trước khi gửi
1. Che phần giữa bằng một hình chữ nhật (khoảng từ 15 đến 85 phần trăm chiều ngang, 28 đến 85 phần trăm chiều cao): phần còn lại phải vẫn đẹp, phần che đi phải thật sự trống.
2. Không có dấu sao Gemini ở góc dưới phải; nếu có, vẫn gửi mình sẽ che.
3. Tên file gợi ý: `nen_lang_v2.png` (chính), `nen_hoang_hon.png`, `nen_dem_le_hoi.png`, `nen_xuan.png`.
