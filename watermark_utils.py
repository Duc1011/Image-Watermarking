from PIL import Image, ImageDraw, ImageFont
import os

def add_text_watermark(input_image_path, text, output_path, font_size=80, opacity=80, position="center"):
    try:
        input_image = Image.open(input_image_path)
        input_image = input_image.convert("RGBA")
        width, height = input_image.size
        # Nếu ảnh quá lớn, thu nhỏ về tối đa 2000 px
        MAX_SIZE = 2000
        if max(width, height) > MAX_SIZE:
            ratio = MAX_SIZE / max(width, height)
            new_w, new_h = int(width * ratio), int(height * ratio)
            input_image = input_image.resize((new_w, new_h))
            width, height = new_w, new_h
        # Tạo lớp phủ trong suốt để vẽ watermark
        overlay = Image.new("RGBA", input_image.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)
        # Vẽ các đường chéo mờ trên ảnh (pattern watermark nền)
        watermark_color_pattern = (255, 255, 255, 30)
        for i in range(0, width + height, 50):
            draw.line((0, height - i, i, height), fill=watermark_color_pattern, width=5)
        # Chuẩn bị font chữ (dùng Arial hoặc font mặc định)    
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
        # Tính toán vị trí để text nằm giữa ảnh    
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        # Vẽ text lên lớp overlay với màu trắng, độ mờ theo tham số
        watermark_color_text = (255, 255, 255, opacity)
        draw.text((x, y), text, fill=watermark_color_text, font=font)
        # Phối hợp lớp overlay với ảnh gốc
        watermarked_image = Image.alpha_composite(input_image, overlay)
        
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Chuyển về RGB nếu lưu JPEG
        ext = os.path.splitext(output_path)[1].lower()
        if ext in [".jpg", ".jpeg"]:
            watermarked_image = watermarked_image.convert("RGB")
        watermarked_image.save(output_path)
        
        return os.path.exists(output_path)
    # Lỗi nếu không thêm được watermark
    except Exception as e:
        print(f"Lỗi thêm text watermark: {e}")
        return False

def add_logo_watermark(input_image_path, logo_path, output_path, position="center", scale=15, opacity=255):
    try:
        if not os.path.exists(input_image_path):
            print(f"Ảnh gốc không tồn tại: {input_image_path}")
            return False
        if not os.path.exists(logo_path):
            print(f"Logo không tồn tại: {logo_path}")
            return False
        # Mở ảnh gốc và chuyển về chế độ RGB
        image = Image.open(input_image_path)
        image = image.convert('RGB')
        width, height = image.size
        # Thu nhỏ ảnh nếu quá lớn (tương tự hàm text)
        MAX_SIZE = 2000
        if max(width, height) > MAX_SIZE:
            ratio = MAX_SIZE / max(width, height)
            new_w, new_h = int(width * ratio), int(height * ratio)
            image = image.resize((new_w, new_h))
            width, height = new_w, new_h
        # Mở logo và chuyển RGBA
        logo = Image.open(logo_path)
        logo = logo.convert('RGBA')
        logo_w, logo_h = logo.size
        # Tính toán kích cỡ logo mới theo phần trăm (scale%)
        min_size = min(width, height)
        new_logo_size = int(min_size * scale / 100)
        
        if logo_w > logo_h:
            new_logo_w = new_logo_size
            new_logo_h = int(logo_h * new_logo_size / logo_w)
        else:
            new_logo_h = new_logo_size
            new_logo_w = int(logo_w * new_logo_size / logo_h)
        
        logo = logo.resize((new_logo_w, new_logo_h))
        # Điều chỉnh độ trong suốt của logo nếu opacity < 255
        if opacity < 255:
            logo_data = logo.getdata()
            new_data = []
            for item in logo_data:
                new_data.append((item[0], item[1], item[2], int(item[3] * opacity / 255)))
            logo.putdata(new_data)
        # Xác định vị trí dán logo
        if position == "center":
            paste_x = (width - new_logo_w) // 2
            paste_y = (height - new_logo_h) // 2
        elif position == "topleft":
            paste_x, paste_y = 20, 20
        elif position == "topright":
            paste_x = width - new_logo_w - 20
            paste_y = 20
        elif position == "bottomleft":
            paste_x = 20
            paste_y = height - new_logo_h - 20
        elif position == "bottomright":
            paste_x = width - new_logo_w - 20
            paste_y = height - new_logo_h - 20
        else:
            paste_x = (width - new_logo_w) // 2
            paste_y = (height - new_logo_h) // 2
        # Chèn logo (có alpha) lên ảnh
        image = image.convert('RGBA')
        image.paste(logo, (paste_x, paste_y), logo)
        # Lưu ảnh kết quả (chuyển về RGB trước khi save)
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        image = image.convert('RGB')
        image.save(output_path, quality=90)
        
        return os.path.exists(output_path)
        #Lỗi nếu không thêm được watermark
    except Exception as e:
        print(f"Lỗi thêm logo watermark: {e}")
        return False

def get_supported_formats():
    return [
        ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp"),
        ("JPEG files", "*.jpg *.jpeg"),
        ("PNG files", "*.png"),
        ("All files", "*.*")
    ]

def validate_image_file(file_path):
    try:
        with Image.open(file_path) as img:
            img.verify()
        return True
    except:
        return False 