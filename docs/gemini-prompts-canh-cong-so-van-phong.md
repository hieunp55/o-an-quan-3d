# Prompt vẽ lại cảnh Công sở và Văn phòng cho khít với bàn cờ

**Vì sao làm lại:** nền cũ được vẽ riêng, nên góc nhìn, độ nghiêng mặt đất và cỡ nhà cửa không khớp với bàn cờ. Bàn cờ trông như dán nổi lên trên.

**Cách mới:** đưa chính ảnh bàn cờ cho Gemini và bảo nó **vẽ tiếp ra xung quanh**, giữ nguyên bàn cờ. Bàn cờ và cảnh xung quanh sẽ cùng góc nhìn, cùng ánh sáng, nối liền nhau. Khi có ảnh, mình đo lại vị trí các ô rồi dùng nguyên ảnh đó trong game.

Cách làm:
1. Tải ảnh bàn cờ ở đầu mỗi mục (bấm link, rồi bấm nút tải xuống ở góc phải).
2. Gửi ảnh đó cho Gemini cùng prompt (copy nguyên khối chữ trong ô).
3. Lưu ảnh đúng tên ghi ở đầu mục, khổ 21:9, từ 3360x1440 trở lên, rồi gửi cho mình.

Kiểm tra trước khi gửi: đặt ảnh mới cạnh ảnh bàn cờ gốc. Bàn cờ trong ảnh mới phải giống hệt bản gốc: đủ 10 sân nhỏ, 2 ô quan, cùng nhà, cùng màu. Không được thêm người, xe hay đồ vật đè lên bàn cờ.

---

## 1. Công sở: `cs_canh.png`

Ảnh đính kèm: [cs_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/cs_ban.png)

```
Mở rộng ảnh đính kèm thành một ảnh khổ 21:9 ngang. GIỮ NGUYÊN HOÀN TOÀN bàn cờ trong ảnh: không đổi hình dạng, không đổi màu, không thêm bớt nhà, cây, người hay chi tiết nào trên bàn cờ, không xoay, không đổi góc nhìn. Bàn cờ nằm giữa ảnh theo chiều ngang, hơi lệch xuống dưới, chiếm khoảng 62% chiều rộng ảnh và khoảng 75% chiều cao ảnh.

Vẽ tiếp khung cảnh xung quanh bàn cờ như thể bàn cờ là một khu phố thu nhỏ nằm giữa trung tâm một thành phố Việt Nam ngày nay. Dùng ĐÚNG góc nhìn từ trên cao chếch khoảng 50 độ như bàn cờ, cùng độ nghiêng mặt đất, cùng hướng ánh nắng sáng sớm vàng ấm, cùng phong cách 3D hoạt hình đồ chơi mô hình, cùng tỉ lệ: một tòa nhà bên ngoài to ngang các tòa nhà trên bàn cờ.

- Vỉa hè và hàng rào cây quanh bàn cờ nối liền ra ngoài thành vỉa hè thật, mép bàn cờ không còn là một khối nổi.
- Phía trên (sau bàn cờ): phố tiếp tục lùi xa với các tòa văn phòng kính cao tầng, nhà kiểu Pháp màu vàng mái ngói đỏ, tuyến metro trên cao, hàng cây xanh, xa nhất là đường chân trời thành phố và bầu trời có mây.
- Hai bên trái phải: các tòa nhà và hàng cây cùng cỡ, đường phố có vài xe buýt, taxi nhỏ, nối thẳng với đường ngang ở giữa bàn cờ.
- Phía dưới (trước bàn cờ): một dải vỉa hè lát đá xám với vài chậu cây và ghế đá thấp, không che bàn cờ.
KHÔNG có: chữ (kể cả bảng hiệu), logo, khung viền, watermark, người đứng ngoài bàn cờ quá to.
```

---

## 2. Văn phòng: `vp_canh.png`

Ảnh đính kèm: [vp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/vp_ban.png)

```
Mở rộng ảnh đính kèm thành một ảnh khổ 21:9 ngang. GIỮ NGUYÊN HOÀN TOÀN mô hình tầng văn phòng trong ảnh: không đổi hình dạng, không đổi màu, không thêm bớt phòng, bàn ghế, cây hay người, không xoay, không đổi góc nhìn. Mô hình nằm giữa ảnh theo chiều ngang, hơi lệch xuống dưới, chiếm khoảng 64% chiều rộng ảnh và khoảng 75% chiều cao ảnh.

Vẽ tiếp khung cảnh xung quanh như thể mô hình này là một tầng văn phòng thật được cắt lớp, nằm ở tầng cao của một tòa tháp kính giữa thành phố Việt Nam ngày nay. Dùng ĐÚNG góc nhìn từ trên cao chếch khoảng 50 độ như mô hình, cùng độ nghiêng sàn, cùng hướng ánh nắng sáng sớm vàng ấm, cùng phong cách 3D hoạt hình đồ chơi mô hình.

- Quanh mép mô hình là phần sàn bê tông và khung kính của tòa tháp, cắt gọn, nối liền với mép mô hình.
- Bên dưới và phía sau mô hình, xa và nhỏ hơn hẳn: thành phố nhìn từ trên cao với các tòa nhà cao tầng, một dòng sông uốn lượn có cầu, hàng cây xanh, nhỏ dần về phía đường chân trời; trên cùng là bầu trời có mây trắng.
- Hai bên trái phải: vài tòa tháp kính cao lân cận, chỉ thấy phần trên, cùng phong cách.
- Phía dưới (trước mô hình): mây mỏng và nóc các tòa nhà thấp hơn, không che mô hình.
KHÔNG có: chữ (kể cả bảng hiệu, màn hình có chữ), logo, khung viền, watermark.
```

---

## Mình sẽ làm gì khi có ảnh
Mình đo lại vị trí 10 sân và 2 ô quan trên ảnh mới, rồi dùng nguyên ảnh đó cho Công sở và Văn phòng (bỏ nền rời). Bàn cờ sẽ liền một khối với cảnh, không còn bị lệch.
