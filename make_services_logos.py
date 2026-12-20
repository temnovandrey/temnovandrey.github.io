import os
from PIL import Image, ImageDraw, ImageFont

SIZE = 1000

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

font_icon = get_font(125, bold=True)
font_top = get_font(38, bold=True)
font_title = get_font(78, bold=True)
font_sub = get_font(42, bold=False)
font_badge = get_font(40, bold=True)

services = [
    {
        "filename": "service_ege.png",
        "c1": (23, 37, 84),
        "c2": (37, 99, 235),
        "accent": (59, 130, 246),
        "icon": "100",
        "top": "ПОДГОТОВКА К ЭКЗАМЕНУ",
        "line1": "ЕГЭ ПО",
        "line2": "ИНФОРМАТИКЕ",
        "sub": "10–11 классы • КЕГЭ и Python",
        "badge": "1 500 ₽ / 60 мин"
    },
    {
        "filename": "service_oge.png",
        "c1": (15, 23, 42),
        "c2": (2, 132, 199),
        "accent": (14, 165, 233),
        "icon": "ОГЭ",
        "top": "ПОДГОТОВКА НА «5»",
        "line1": "ОГЭ ПО",
        "line2": "ИНФОРМАТИКЕ",
        "sub": "8–9 классы • Теория и практика",
        "badge": "1 500 ₽ / 60 мин"
    },
    {
        "filename": "service_python.png",
        "c1": (30, 27, 75),
        "c2": (79, 70, 229),
        "accent": (99, 102, 241),
        "icon": "</>",
        "top": "ОБУЧЕНИЕ С НУЛЯ",
        "line1": "PYTHON И",
        "line2": "ИНФОРМАТИКА",
        "sub": "7–11 классы • Школьная программа",
        "badge": "1 500 ₽ / 60 мин"
    }
]

for srv in services:
    img = Image.new("RGB", (SIZE, SIZE), srv["c1"])
    draw = ImageDraw.Draw(img)

    for y in range(SIZE):
        ratio = y / SIZE
        r = int(srv["c1"][0] + (srv["c2"][0] - srv["c1"][0]) * ratio)
        g = int(srv["c1"][1] + (srv["c2"][1] - srv["c1"][1]) * ratio)
        b = int(srv["c1"][2] + (srv["c2"][2] - srv["c1"][2]) * ratio)
        draw.line([(0, y), (SIZE, y)], fill=(r, g, b))

    draw.ellipse((-150, -150, 480, 480), fill=srv["accent"])
    draw.ellipse((520, 520, 1150, 1150), fill=srv["c2"])

    draw.rounded_rectangle((45, 45, SIZE - 45, SIZE - 45), radius=120, outline=(191, 219, 254), width=5)

    def draw_centered(y, text, font, fill):
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text(((SIZE - tw) // 2, y), text, font=font, fill=fill)

    draw.rounded_rectangle((310, 115, 690, 295), radius=40, fill="#ffffff")
    draw_centered(132, srv["icon"], font_icon, srv["c1"])

    draw_centered(345, srv["top"], font_top, "#bfdbfe")
    draw_centered(405, srv["line1"], font_title, "#ffffff")
    draw_centered(495, srv["line2"], font_title, "#ffffff")
    draw_centered(615, srv["sub"], font_sub, "#e2e8f0")

    draw.rounded_rectangle((220, 725, 780, 825), radius=28, fill="#0f172a", outline="#93c5fd", width=3)
    draw_centered(748, srv["badge"], font_badge, "#ffffff")

    img.save(srv["filename"], quality=95)
    print(f"Создан файл: {srv['filename']}")
