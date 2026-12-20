import os
from PIL import Image, ImageDraw, ImageFont

SIZE = 1000
img = Image.new("RGB", (SIZE, SIZE), "#1e3a8a")
draw = ImageDraw.Draw(img)

for y in range(SIZE):
    ratio = y / SIZE
    r = int(23 + (37 - 23) * ratio)
    g = int(37 + (99 - 37) * ratio)
    b = int(84 + (235 - 84) * ratio)
    draw.line([(0, y), (SIZE, y)], fill=(r, g, b))

draw.ellipse((-180, -180, 520, 520), fill=(29, 78, 216))
draw.ellipse((480, 480, 1180, 1180), fill=(59, 130, 246))

def get_font(size):
    font_names = ["segoeuib.ttf", "arialbd.ttf", "consolab.ttf"]
    for name in font_names:
        path = os.path.join("C:\\Windows\\Fonts", name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

font_code = get_font(280)

draw.rounded_rectangle((180, 260, 820, 740), radius=90, fill="#ffffff")

text = "</>"
bbox = draw.textbbox((0, 0), text, font=font_code)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
draw.text(((SIZE - tw) // 2, (SIZE - th) // 2 - 25), text, font=font_code, fill="#1e3a8a")

output_file = "logo_yandex.png"
img.save(output_file, quality=95)
print(f"Готово! Чистый логотип для Яндекса сохранён в файл: {output_file}")
