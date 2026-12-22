# Góc nhạc của tôi

Trang nghe nhạc cá nhân, viết bằng Vue 3 + Vite. Độc lập với phần CodeIgniter của repo.

```bash
npm install
npm run dev      # chạy thử
npm run build    # tạo thư mục dist/, chép lên máy chủ tĩnh nào cũng chạy
```

- `src/songs.js`: danh sách nhạc có sẵn. Thêm bài bằng cách chép MP3 vào `public/nhac/` và thêm một dòng.
  Bìa vuông để trong `public/bia/`; tuyển tập theo tâm trạng cũng khai báo ở file này.
- `src/songs-more.json`: 100 bài bổ sung, sinh ra từ `tools/tao_them.py` (soạn nhạc, phối khí), `tools/giai_dieu.py` (giai điệu công cộng) và `tools/bia.py` (vẽ bìa).
- `src/composables/`: `usePlayer` (phát nhạc, hàng chờ), `useLibrary` (yêu thích, danh sách phát, file người dùng thêm).
- `src/style.css`: bảng màu. Màu nhấn tự suy ra từ `color` của bài đang phát.
- `tools/tao_nhac.py`: mã sinh ra toàn bộ nhạc có sẵn (cần numpy, ffmpeg).

## Nguồn nhạc

Không dùng bản thu hay mẫu âm của ai. Các bài sáng tác riêng (72 bài, phần lớn do `tao_them.py` soạn theo quy tắc hoà âm) và mọi bản thu trong
`public/nhac/` phát hành theo [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.vi).
36 giai điệu cổ điển, dân ca và Giáng sinh còn lại đã thuộc phạm vi công cộng; tác giả ghi cạnh từng bài.
File người dùng thêm được lưu trong IndexedDB của trình duyệt, không gửi đi đâu.
