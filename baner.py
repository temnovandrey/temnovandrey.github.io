import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

WIDTH, HEIGHT = 1920, 640

img = Image.new("RGB", (WIDTH, HEIGHT), "#1e3a8a")
draw = ImageDraw.Draw(img)

for x in range(WIDTH):
    ratio = x / WIDTH
    r = int(30 + (37 - 30) * ratio)
    g = int(58 + (99 - 58) * ratio)
    b = int(138 + (235 - 138) * ratio)
    draw.line([(x, 0), (x, HEIGHT)], fill=(r, g, b))

draw.ellipse((WIDTH - 620, -200, WIDTH + 120, 540), fill=(59, 130, 246))
draw.ellipse((WIDTH - 560, 140, WIDTH + 80, 760), fill=(29, 78, 216))

def get_font(size, bold=False):
    font_names = [
        "segoeuib.ttf" if bold else "segoeui.ttf",
        "arialbd.ttf" if bold else "arial.ttf",
        "calibrib.ttf" if bold else "calibri.ttf"
    ]
    for name in font_names:
        path = os.path.join("C:\\Windows\\Fonts", name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

font_badge = get_font(22, bold=True)
font_title = get_font(50, bold=True)
font_sub = get_font(26, bold=False)
font_tags = get_font(22, bold=True)
font_url = get_font(22, bold=True)

left_x = 180

draw.rounded_rectangle((left_x, 125, left_x + 480, 168), radius=18, outline="#93c5fd", width=2)
draw.text((left_x + 20, 132), "Андрей Темнов • Онлайн-занятия", font=font_badge, fill="#ffffff")

draw.text((left_x, 192), "Репетитор по информатике", font=font_title, fill="#ffffff")
draw.text((left_x, 254), "и программированию на Python", font=font_title, fill="#ffffff")

draw.text((left_x, 332), "Подготовка к КЕГЭ и ОГЭ с нуля до высоких баллов", font=font_sub, fill="#e2e8f0")
draw.text((left_x, 370), "Практика на собственной платформе «Школьный Contester»", font=font_sub, fill="#e2e8f0")

badges = ["Опыт > 30 лет", "Средний балл ЕГЭ: 74", "МЦКО: высокий уровень"]
bx = left_x
for text in badges:
    bbox = draw.textbbox((0, 0), text, font=font_tags)
    tw = bbox[2] - bbox[0]
    draw.rounded_rectangle((bx, 442, bx + tw + 32, 488), radius=10, fill="#ffffff")
    draw.text((bx + 16, 451), text, font=font_tags, fill="#1e3a8a")
    bx += tw + 46

photo_path = "photo.jpg"
avatar_size = 290
border_size = avatar_size + 14
ax = WIDTH - border_size - 210
ay = 125

if os.path.exists(photo_path):
    avatar = Image.open(photo_path).convert("RGBA")
    avatar = ImageOps.fit(avatar, (avatar_size, avatar_size), centering=(0.5, 0.35))

    mask = Image.new("L", (avatar_size, avatar_size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.ellipse((0, 0, avatar_size, avatar_size), fill=255)

    draw.ellipse((ax, ay, ax + border_size, ay + border_size), fill="#ffffff")
    img.paste(avatar, (ax + 7, ay + 7), mask)

url_text = "temnovandrey.github.io"
url_bbox = draw.textbbox((0, 0), url_text, font=font_url)
uw = url_bbox[2] - url_bbox[0]
ux = ax + (border_size // 2) - (uw // 2)
draw.rounded_rectangle((ux - 18, 444, ux + uw + 18, 486), radius=10, fill="#0f172a")
draw.text((ux, 451), url_text, font=font_url, fill="#ffffff")

output_file = "banner.png"
img.save(output_file, quality=95)
print(f"Готово! Обновлённый баннер для ВК сохранён в файл: {output_file}")
