from PIL import Image, ImageChops, ImageEnhance

def generate_ela(image_path, output_path, quality=90, scale=15):
    # 1. Mở ảnh gốc và chuyển sang hệ màu RGB
    original = Image.open(image_path).convert('RGB')
    
    # 2. Lưu tạm ảnh ở mức nén JPEG cố định
    temp_path = 'temp_resaved.jpg'
    original.save(temp_path, 'JPEG', quality=quality)
    resaved = Image.open(temp_path)
    
    # 3. Tính độ chênh lệch pixel giữa ảnh gốc và ảnh nén lại
    ela_image = ImageChops.difference(original, resaved)
    
    # 4. Khuếch đại độ sáng của phần chênh lệch để mắt thường dễ nhìn
    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    if max_diff == 0:
        max_diff = 1
    
    # Tự động cân chỉnh hoặc dùng hệ số khuếch đại cố định
    auto_scale = 255.0 / max_diff
    ela_image = ImageEnhance.Brightness(ela_image).enhance(auto_scale)

    # 5. Lưu kết quả
    ela_image.save(output_path)
    print(f"Đã xuất ảnh ELA tại: {output_path} (max_diff={max_diff})")

# Ví dụ sử dụng
generate_ela('selfie.jpg', 'ela_result.png', quality=90)

img = Image.open('ela_result.png')
# Cắt góc trên bên trái và tăng độ sáng + tương phản
crop = img.crop((0, 0, 450, 250))
crop = ImageEnhance.Brightness(crop).enhance(4.0)
crop = ImageEnhance.Contrast(crop).enhance(2.0)
crop.save('zoom_text.png')

