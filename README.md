# Hà Lan - Khám phá Văn hóa

Website du lịch văn hóa đa ngôn ngữ bằng tiếng Việt, tiếng Anh và tiếng Trung phồn thể.

## Chạy website

Mở `index.html` trực tiếp hoặc chạy máy chủ tĩnh:

```bash
cd /root/netherlands-project
python3 -m http.server 4173
```

Sau đó truy cập `http://localhost:4173`.

## Nội dung

- Trang chủ, lịch sử, điểm nổi bật
- Ẩm thực & thủ công mỹ nghệ
- Thư viện ảnh và áp phích tải xuống
- Video người dùng cung cấp với phụ đề Việt, Anh và Trung phồn thể
- Nhạc nền được tạo trực tiếp bằng Web Audio
- Trò chơi ghép đôi và quiz
- Lịch trình tham quan, bản đồ và bộ prompt AI
- Bài trình bày PowerPoint
- Hình ảnh, bảng nhân vật, infographic lịch trình, storyboard và video do người dùng cung cấp

## Công cụ AI

- Claude: tạo website
- ChatGPT: tạo ý tưởng và hình ảnh
- UtilLab: giọng nói và phụ đề
- GitHub: lưu trữ công khai

## Tạo file HTML tất cả trong một

```bash
python3 build_single_file.py
```

Lệnh này nhúng CSS, JavaScript, hình ảnh, video, phụ đề và PPT vào `Netherlands-Cultural-Tourism-All-in-One.html`; có thể mở file đó độc lập.
