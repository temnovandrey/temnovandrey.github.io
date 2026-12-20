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

margin = 48
draw.rounded_rectangle(
    (margin, margin, SIZE - margin, SIZE - margin),
    radius=140,
    outline=(147, 197, 253),
    width=6
)

def get_font(size, bold=False):
    font_names = [
        "segoeuib.ttf" if bold else "segoeui.ttf",
        "arialbd.ttf" if bold else "arial.ttf",
        "consolab.ttf" if bold else "consola.ttf"
    ]
    for name in font_names:
        path = os.path.join("C:\\Windows\\Fonts", name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

font_code = get_font(150, bold=True)
font_sub = get_font(44, bold=True)
font_main = get_font(82, bold=True)
font_badge = get_font(46, bold=True)

def draw_centered(y, text, font, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((SIZE - tw) // 2, y), text, font=font, fill=fill)

draw.rounded_rectangle((280, 135, 720, 345), radius=45, fill="#ffffff")
draw_centered(150, "</>", font_code, "#1e3a8a")

draw_centered(405, "РЕПЕТИТОР ПО", font_sub, "#bfdbfe")
draw_centered(465, "ИНФОРМАТИКЕ", font_main, "#ffffff")

draw.rounded_rectangle((170, 610, 830, 710), radius=30, fill="#0f172a", outline="#60a5fa", width=3)
draw_centered(632, "ЕГЭ • ОГЭ • PYTHON", font_badge, "#ffffff")

draw_centered(785, "АНДРЕЙ ТЕМНОВ", font_sub, "#e2e8f0")

output_file = "logo.png"
img.save(output_file, quality=95)
print(f"Готово! Логотип сохранён в файл: {output_file}")
