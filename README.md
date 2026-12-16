# Ô ăn quan 3D

Game Ô ăn quan bằng three.js (quân là nhân vật chibi, ô là nhà).

- `game/index.html`: bản chơi theme làng quê dùng ảnh thật (chơi với máy, 3 mức khó, quan non bật/tắt, Việt/Anh). Ảnh đã xử lý ở `game/assets/`
- `game/prototype-v0.html`: prototype hình khối ban đầu (3 theme)
- `scripts/build_assets.py`: cắt nhân vật, xóa nền, nén ảnh từ `public/content/art/` thành `game/assets/`
- `docs/design.html`: nghiên cứu luật, gameplay theo theme, kiến trúc, asset
- `docs/gemini-prompts-lang-que.md`: prompt vẽ ảnh cho theme làng quê

Chạy thử: `cd game && python3 -m http.server 8000` rồi mở http://localhost:8000 (cần mạng để tải three.js).
