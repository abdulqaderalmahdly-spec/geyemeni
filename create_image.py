from PIL import Image, ImageDraw, ImageFont

# إنشاء صورة بيضاء بحجم 200x200
img = Image.new('RGB', (200, 200), color = 'white')

d = ImageDraw.Draw(img)
# إضافة نص
try:
    # محاولة استخدام خط موجود
    font = ImageFont.truetype("DejaVuSans.ttf", 20)
except IOError:
    # استخدام الخط الافتراضي إذا لم يكن الخط المحدد موجودًا
    font = ImageFont.load_default()

d.text((10,10), "Test Image", fill=(0,0,0), font=font)

# حفظ الصورة
img.save("dummy_image.png")

print("تم إنشاء dummy_image.png")
