# Prompt vẽ lại bàn cờ Văn phòng gọn hơn: `vp_ban_v2.png`

**Vì sao vẽ lại:** bàn Văn phòng hiện tại dài gấp 3,4 lần chiều cao (2 đầu phòng khách và phòng họp rất rộng). Trên điện thoại, muốn bàn không tràn ra hai mép thì bàn phải nhỏ lại, để hở nhiều sàn phía trước. Bản mới có tỉ lệ gọn như bàn Công sở (dài khoảng 2,3 lần chiều cao), nên hiện to hơn mà vẫn nằm trọn trong màn hình. Bàn mới dùng cho cả Văn phòng lẫn Tầng thượng.

Cách làm:
1. Tải 2 ảnh tham chiếu (bấm link, rồi bấm nút tải xuống ở góc phải):
   - Ảnh 1, phong cách: [vp_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/vp_ban.png)
   - Ảnh 2, bố cục và tỉ lệ: [cs_ban.png](https://github.com/hieunp55/o-an-quan-3d/blob/main/public/content/art/cs_ban.png)
2. Gửi cả 2 ảnh cho Gemini cùng prompt dưới đây (copy nguyên khối chữ).
3. Lưu tên **`vp_ban_v2.png`**, khổ 16:9 (từ 2720x1530 trở lên), gửi lại cho mình. Nền trắng là được, mình tự xoá nền.

Kiểm tra trước khi gửi: bàn cờ chiếm gần trọn chiều ngang ảnh giống ảnh 2, có đủ 5 phòng hàng trên, 5 phòng hàng dưới, một lối đi ở giữa, và 2 khu ở hai đầu. Sàn mỗi phòng phải có khoảng trống để đứng người.

```
Attached image 1 is the STYLE reference: a 3D cut-away model of a modern office floor (realistic bright 3D, white walls, grey carpet, white desks, black chairs, plants, glass walls). Attached image 2 is the LAYOUT, PROPORTION and CAMERA reference: copy its overall board shape, its width-to-height proportion (about 2.3 : 1), its size and position in the frame, and the same camera (high oblique view looking down about 50 degrees, straight-on, symmetric left and right).
Draw a NEW compact office floor board in the exact style of image 1, but with the layout of image 2:
- one long straight central corridor across the middle (light floor, like the corridor in image 1);
- a row of 5 equal, almost square office rooms ABOVE the corridor, separated by low white partition walls; in each room the desks and chairs stand only along the BACK wall, the front half of the room floor is EMPTY grey carpet;
- a row of 5 equal, almost square office rooms BELOW the corridor; in each room the desks stand only along the FRONT wall (nearest to the viewer), the back half of the room floor is EMPTY grey carpet;
- at the LEFT end: a compact director's lounge (wood floor, bookshelf, small sofa) and at the RIGHT end: a compact meeting room (round meeting table), each about as wide as ONE office room and as tall as both rows together, with a short curved glass wall on the outer side; the middle of each end area is an EMPTY open floor where a figure can stand;
- the whole board is a clean low-walled cut-away floor plate with a white outer wall, like image 1, but much shorter left to right: the board spans about 94% of the image width, and its height is about 40% of its width.
Every room must be at the same position as the yards in image 2 so that game pieces fit on them.
NO people, NO characters, NO text, NO logo, NO watermark. Pure flat white background around the board (no city, no sky, no floor outside the board), only a soft contact shadow directly under the board. Same lighting as image 1. Size 2720x1530 (16:9).
```
