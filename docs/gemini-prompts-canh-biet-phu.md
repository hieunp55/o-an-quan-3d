# Prompt vẽ lại cảnh Biệt phủ cho khít với bàn cờ

Cùng cách đã làm cho Công sở: đưa chính ảnh bàn cờ cho Gemini và bảo nó **vẽ tiếp ra xung quanh**, giữ nguyên bàn cờ. Rút kinh nghiệm từ Công sở: bàn cờ phải to, chiếm gần hết khung, và giữ con đường lát đá ở giữa hai hàng sân.

Cách làm:
1. Tải ảnh bàn cờ: [bp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/bp_ban.png) (bấm link, rồi bấm nút tải xuống ở góc phải).
2. Gửi ảnh đó cho Gemini cùng prompt bên dưới (copy nguyên khối chữ).
3. Lưu ảnh tên `bp_canh.png`, khổ 21:9 (càng to càng tốt, từ 3360x1440 nếu được), rồi gửi cho mình.

Kiểm tra trước khi gửi: bàn cờ trong ảnh mới phải giống bản gốc: đủ 10 sân có hàng rào cây, con đường lát đá ở giữa, 2 dinh thự quan hai đầu, không có gì đè lên bàn cờ.

```
Mở rộng ảnh đính kèm thành một ảnh khổ 21:9 ngang. GIỮ NGUYÊN HOÀN TOÀN bàn cờ trong ảnh: không đổi hình dạng, không đổi màu, không thêm bớt nhà, cây, hàng rào, người hay chi tiết nào trên bàn cờ, giữ nguyên con đường lát đá chạy ngang giữa hai hàng sân, không xoay, không đổi góc nhìn. Bàn cờ nằm giữa ảnh theo chiều ngang, hơi lệch xuống dưới, chiếm khoảng 85% chiều rộng ảnh và khoảng 80% chiều cao ảnh; hai dinh thự quan ở hai đầu bàn cờ nằm sát hai mép trái phải của ảnh.

Vẽ tiếp khung cảnh xung quanh bàn cờ như thể bàn cờ là một khu biệt phủ cao cấp nằm cạnh một hồ nước ở Việt Nam ngày nay. Dùng ĐÚNG góc nhìn từ trên cao chếch khoảng 50 độ như bàn cờ, cùng độ nghiêng mặt đất, cùng hướng ánh nắng sáng sớm vàng ấm, cùng phong cách 3D hoạt hình đồ chơi mô hình, cùng tỉ lệ: một căn biệt thự bên ngoài to ngang các căn nhà trên bàn cờ.

- Sân lát đá kem và hàng rào cây quanh bàn cờ nối liền ra ngoài thành lối đi và thảm cỏ thật, mép bàn cờ không còn là một khối nổi.
- Phía trên (sau bàn cờ), chỉ là một dải hẹp khoảng 15% chiều cao ảnh: hồ nước xanh có cầu gỗ cong, hàng cọ, dãy biệt thự mái ngói đỏ và biệt thự hiện đại mái bằng, xa nhất là đồi xanh và bầu trời có mây.
- Hai bên trái phải: phần còn lại của khu biệt phủ, có cây cọ, cây bàng, bồn hoa, đèn sân vườn thấp, cùng cỡ với bàn cờ.
- Phía dưới (trước bàn cờ): một dải lối đi lát đá kem hẹp với vài chậu cây thấp, không che bàn cờ.
KHÔNG có: chữ (kể cả bảng hiệu), logo, khung viền, watermark, người hay xe đứng ngoài bàn cờ quá to.
```

## Mình sẽ làm gì khi có ảnh
Mình đo lại vị trí 10 sân và 2 ô quan trên ảnh mới, rồi dùng nguyên ảnh đó cho Biệt phủ (bỏ nền rời), giống Công sở.
