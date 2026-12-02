# Image Watermarking

Ứng dụng desktop thêm chữ hoặc logo lên ảnh. Đây là đồ án cơ sở 1 ngành Công nghệ Phần mềm, dùng Tkinter cho giao diện và Pillow để xử lý ảnh trên máy.

## Tính năng

- **Watermark chữ** đặt nội dung ở giữa ảnh, cho phép chỉnh cỡ chữ và độ mờ.
- **Watermark logo** cho phép chọn giữa ảnh hoặc một trong bốn góc, chỉnh kích thước và độ mờ.
- Lưu ảnh kết quả trong thư mục `output/` bên cạnh `app.py`, với hậu tố `_watermarked`.
- Thu nhỏ ảnh có cạnh dài hơn 2.000 px về 2.000 px và giữ tỷ lệ ảnh.

## Cài đặt và chạy trên Windows

Cần Python 3.10 trở lên có Tkinter. Dùng PowerShell trong thư mục dự án để tạo môi trường, cài Pillow và chạy ứng dụng.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## Cách sử dụng

1. Bấm **Chọn** trong mục **Chọn ảnh gốc**.
2. Chọn **Logo Watermark** để mở tệp logo, hoặc **Text Watermark** để nhập nội dung.
3. Điều chỉnh các thông số rồi bấm **Thêm Watermark**.
4. Mở thư mục `output/` để xem ảnh kết quả. Ví dụ, `photo.png` tạo ra `output/photo_watermarked.png`.

Hộp thoại chọn ảnh liệt kê các định dạng JPEG, PNG, BMP, GIF, TIFF và WebP. Với ảnh động, ứng dụng xử lý khung hình đầu tiên.

## Cấu trúc mã nguồn

| Tệp | Vai trò |
| --- | --- |
| `app.py` | Giao diện Tkinter, chọn ảnh và nhận các tùy chọn watermark. |
| `watermark_utils.py` | Kiểm tra tệp ảnh, tạo watermark và lưu kết quả. |
| `requirements.txt` | Phiên bản Pillow dùng cho dự án. |
