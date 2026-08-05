import os
import math
import random
from PIL import Image, ImageDraw, ImageFont

assets_dir = r"C:\Users\dnjsf\.gemini\antigravity\scratch\life-four-cuts\assets"
logo1_path = os.path.join(assets_dir, "wfk_korea_logo.png")
logo2_path = os.path.join(assets_dir, "KOICA_cambodia_logo.png")

logo_wfk = Image.open(logo1_path).convert("RGBA") if os.path.exists(logo1_path) else None
logo_koica = Image.open(logo2_path).convert("RGBA") if os.path.exists(logo2_path) else None

LAYOUTS = {
    'grid22': {
        'w': 1200, 'h': 1340,
        'photos': [(45, 45, 540, 540), (615, 45, 540, 540), (45, 615, 540, 540), (615, 615, 540, 540)]
    },
    'grid22v': {
        'w': 1200, 'h': 1600,
        'photos': [(60, 60, 525, 700), (615, 60, 525, 700), (60, 790, 525, 700), (615, 790, 525, 700)]
    },
    'strip3': {
        'w': 1200, 'h': 2800,
        'photos': [(60, 70, 1080, 780), (60, 880, 1080, 780), (60, 1690, 1080, 780)]
    },
    'strip4': {
        'w': 1200, 'h': 3600,
        'photos': [(60, 60, 1080, 760), (60, 850, 1080, 760), (60, 1640, 1080, 760), (60, 2430, 1080, 760)]
    }
}

font_khmer_bold = "C:/Windows/Fonts/LeelaUIb.ttf"
font_khmer_reg = "C:/Windows/Fonts/LeelawUI.ttf"
font_latin_bold = "C:/Windows/Fonts/arialbd.ttf"
font_latin_reg = "C:/Windows/Fonts/arial.ttf"

def get_font_khmer(size, bold=True):
    path = font_khmer_bold if bold else font_khmer_reg
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def get_font_latin(size, bold=True):
    path = font_latin_bold if bold else font_latin_reg
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def draw_star(draw, cx, cy, r_out, r_in, color):
    points = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        angle = i * math.pi / 5 - math.pi / 2
        points.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(points, fill=color)

def draw_heart(draw, cx, cy, size, color):
    top_r = size // 2
    draw.ellipse([cx - size, cy - top_r, cx, cy + top_r], fill=color)
    draw.ellipse([cx, cy - top_r, cx + size, cy + top_r], fill=color)
    draw.polygon([(cx - size, cy), (cx + size, cy), (cx, cy + int(size * 1.3))], fill=color)

def draw_flower(draw, cx, cy, radius, petal_color, center_color):
    num_petals = 5
    for i in range(num_petals):
        angle = i * 2 * math.pi / num_petals
        px = cx + int(radius * 0.7 * math.cos(angle))
        py = cy + int(radius * 0.7 * math.sin(angle))
        pr = int(radius * 0.6)
        draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=petal_color)
    cr = int(radius * 0.4)
    draw.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=center_color)

def draw_banner_with_logos(canvas_img, draw, w, y, height, main_text, sub_text, bg_color, text_color):
    # Draw background banner bar
    draw.rectangle([0, y, w, y + height], fill=bg_color)
    draw.line([0, y, w, y], fill=(255, 255, 255, 220), width=6)
    draw.line([0, y + height, w, y + height], fill=(255, 255, 255, 220), width=6)

    # 1. Place Logos on Left and Right inside banner
    padding_x = 25
    padding_y = 12
    max_logo_h = height - (padding_y * 2)

    logo_wfk_w = 0
    logo_koica_w = 0

    if logo_wfk:
        # Resize wfk_korea_logo (Left)
        orig_w, orig_h = logo_wfk.size
        scale = max_logo_h / float(orig_h)
        new_w = int(orig_w * scale)
        new_h = int(orig_h * scale)
        resized_wfk = logo_wfk.resize((new_w, new_h), Image.LANCZOS)
        
        logo_x = padding_x
        logo_y = y + (height - new_h) // 2
        canvas_img.paste(resized_wfk, (logo_x, logo_y), resized_wfk)
        logo_wfk_w = new_w + padding_x

    if logo_koica:
        # Resize KOICA_cambodia_logo (Right)
        orig_w, orig_h = logo_koica.size
        scale = max_logo_h / float(orig_h)
        new_w = int(orig_w * scale)
        new_h = int(orig_h * scale)
        resized_koica = logo_koica.resize((new_w, new_h), Image.LANCZOS)
        
        logo_x = w - padding_x - new_w
        logo_y = y + (height - new_h) // 2
        canvas_img.paste(resized_koica, (logo_x, logo_y), resized_koica)
        logo_koica_w = new_w + padding_x

    # 2. Render Text Centered in the available middle space
    font_k = get_font_khmer(44, bold=True)
    font_e = get_font_latin(30, bold=False)

    bbox_k = draw.textbbox((0, 0), main_text, font=font_k)
    bbox_e = draw.textbbox((0, 0), sub_text, font=font_e)

    tw_k, th_k = bbox_k[2] - bbox_k[0], bbox_k[3] - bbox_k[1]
    tw_e, th_e = bbox_e[2] - bbox_e[0], bbox_e[3] - bbox_e[1]

    total_text_h = th_k + th_e + 10
    start_y = y + (height - total_text_h) // 2 - 4

    draw.text(((w - tw_k) // 2, start_y), main_text, fill=text_color, font=font_k)
    draw.text(((w - tw_e) // 2, start_y + th_k + 8), sub_text, fill=(255, 255, 255, 230), font=font_e)

def build_overlay(layout_key, deco_idx):
    info = LAYOUTS[layout_key]
    w, h = info['w'], info['h']
    photos = info['photos']
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    banner_h = 145 if h >= 2800 else 135

    # Theme 1: School Festival
    if deco_idx == 1:
        flag_w = 75
        flag_h = 90
        colors = [(255, 99, 132, 240), (255, 205, 86, 240), (75, 192, 192, 240), (54, 162, 235, 240), (153, 102, 255, 240)]
        for x in range(0, w, flag_w):
            c = colors[(x // flag_w) % len(colors)]
            draw.polygon([(x, 0), (x + flag_w, 0), (x + flag_w // 2, flag_h)], fill=c)
        draw.line([(0, 0), (w, 0)], fill=(255, 255, 255, 255), width=8)

        for px, py, pw, ph in photos:
            draw_star(draw, px + 28, py + 28, 22, 10, (255, 215, 0, 240))
            draw_star(draw, px + pw - 28, py + 28, 22, 10, (255, 215, 0, 240))

        draw_banner_with_logos(img, draw, w, h - banner_h - 10, banner_h, "ពិធីបុណ្យសាលារៀន", "HAPPY SCHOOL FESTIVAL", (255, 99, 132, 240), (255, 255, 255, 255))

    # Theme 2: Dream & Hope
    elif deco_idx == 2:
        balloon_colors = [(255, 182, 193, 235), (176, 224, 230, 235), (255, 255, 204, 235), (221, 160, 221, 235)]
        for i in range(8):
            bx = int(80 + (w - 160) * (i / 7))
            by = 55 if i % 2 == 0 else 85
            draw.ellipse([bx - 32, by - 42, bx + 32, by + 42], fill=balloon_colors[i % len(balloon_colors)])
            draw.line([(bx, by + 42), (bx, by + 90)], fill=(220, 220, 220, 200), width=3)

        for px, py, pw, ph in photos:
            draw_star(draw, px - 18 if px > 100 else px + pw + 18, py + ph // 2, 24, 11, (255, 215, 0, 240))

        draw_banner_with_logos(img, draw, w, h - banner_h - 10, banner_h, "ហោះទៅរកក្តីស្រមៃ", "DREAM BIG & SHINE", (106, 90, 205, 240), (255, 255, 255, 255))

    # Theme 3: School Memories
    elif deco_idx == 3:
        tape_color = (255, 235, 150, 225)
        for px, py, pw, ph in photos:
            draw.polygon([(px - 15, py - 10), (px + 45, py - 22), (px + 55, py + 8), (px - 5, py + 20)], fill=tape_color)
            draw.polygon([(px + pw - 45, py + ph - 8), (px + pw + 15, py + ph - 20), (px + pw + 25, py + ph + 10), (px + pw - 35, py + ph + 22)], fill=tape_color)
            draw_heart(draw, px + pw - 30, py + 30, 16, (255, 99, 132, 230))

        draw_banner_with_logos(img, draw, w, h - banner_h - 10, banner_h, "ការចងចាំដ៏មានតម្លៃ", "SWEET SCHOOL MEMORIES", (60, 179, 113, 240), (255, 255, 255, 255))

    # Theme 4: Lovely Friends
    elif deco_idx == 4:
        flowers_pos = [(55, 55), (w - 55, 55), (55, h - 170), (w - 55, h - 170)]
        for fx, fy in flowers_pos:
            draw_flower(draw, fx, fy, 35, (255, 182, 193, 240), (255, 215, 0, 255))

        for px, py, pw, ph in photos:
            draw_heart(draw, px + pw // 2, py - 18 if py > 80 else py + ph + 18, 18, (255, 105, 180, 235))

        draw_banner_with_logos(img, draw, w, h - banner_h - 10, banner_h, "មិត្តភាពជាអមតៈ", "BEST FRIENDS FOREVER", (255, 105, 180, 240), (255, 255, 255, 255))

    # Theme 5: Cheer Up Champion
    elif deco_idx == 5:
        draw.rectangle([0, 0, w, 45], fill=(218, 165, 32, 240))
        for i in range(5):
            sx = int(120 + (w - 240) * (i / 4))
            draw_star(draw, sx, 65, 25, 12, (255, 215, 0, 240))

        draw.ellipse([30, h - 160, 130, h - 60], fill=(255, 215, 0, 245))
        draw.ellipse([w - 130, h - 160, w - 30, h - 60], fill=(255, 215, 0, 245))

        draw_banner_with_logos(img, draw, w, h - banner_h - 10, banner_h, "អ្នកគឺជាជើងឯកថ្ងៃនេះ", "CHAMPION & CHEER UP", (30, 144, 255, 240), (255, 255, 255, 255))

    return img

generated_files = []
for layout_name in LAYOUTS:
    for idx in range(1, 6):
        filename = f"{layout_name}_deco_{idx:02d}.png"
        filepath = os.path.join(assets_dir, filename)
        img = build_overlay(layout_name, idx)
        img.save(filepath, "PNG")
        generated_files.append((filename, img.size))

print(f"Successfully generated all {len(generated_files)} PNG overlays with Khmer + English text and WFK/KOICA logos!")
