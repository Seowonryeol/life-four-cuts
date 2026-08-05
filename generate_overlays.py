import os
import math
import random
from PIL import Image, ImageDraw, ImageFont

assets_dir = r"C:\Users\dnjsf\.gemini\antigravity\scratch\life-four-cuts\assets"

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

# Malgun Gothic fonts for clean Korean rendering
font_path_bold = "C:/Windows/Fonts/malgunbd.ttf"
font_path_reg = "C:/Windows/Fonts/malgun.ttf"

def get_font(size, bold=True):
    path = font_path_bold if bold else font_path_reg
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

def draw_banner(draw, w, y, height, main_text, sub_text, bg_color, text_color):
    draw.rectangle([0, y, w, y + height], fill=bg_color)
    draw.line([0, y, w, y], fill=(255, 255, 255, 220), width=6)
    draw.line([0, y + height, w, y + height], fill=(255, 255, 255, 220), width=6)
    
    font_m = get_font(52, bold=True)
    font_s = get_font(32, bold=False)
    
    bbox1 = draw.textbbox((0, 0), main_text, font=font_m)
    tw1, th1 = bbox1[2] - bbox1[0], bbox1[3] - bbox1[1]
    
    if sub_text:
        bbox2 = draw.textbbox((0, 0), sub_text, font=font_s)
        tw2, th2 = bbox2[2] - bbox2[0], bbox2[3] - bbox2[1]
        total_h = th1 + th2 + 10
        start_y = y + (height - total_h) / 2
        draw.text(((w - tw1) / 2, start_y), main_text, fill=text_color, font=font_m)
        draw.text(((w - tw2) / 2, start_y + th1 + 10), sub_text, fill=(255, 255, 255, 220), font=font_s)
    else:
        draw.text(((w - tw1) / 2, y + (height - th1) / 2 - 4), main_text, fill=text_color, font=font_m)

def build_overlay(layout_key, deco_idx):
    info = LAYOUTS[layout_key]
    w, h = info['w'], info['h']
    photos = info['photos']
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    banner_h = 140 if h >= 2800 else 120

    # 1. 학교 축제 (School Festival)
    if deco_idx == 1:
        flag_w = 75
        flag_h = 90
        colors = [(255, 99, 132, 240), (255, 205, 86, 240), (75, 192, 192, 240), (54, 162, 235, 240), (153, 102, 255, 240)]
        for x in range(0, w, flag_w):
            c = colors[(x // flag_w) % len(colors)]
            draw.polygon([(x, 0), (x + flag_w, 0), (x + flag_w // 2, flag_h)], fill=c)
        draw.line([(0, 0), (w, 0)], fill=(255, 255, 255, 255), width=8)

        # Corner stars on photos
        for px, py, pw, ph in photos:
            draw_star(draw, px + 28, py + 28, 22, 10, (255, 215, 0, 240))
            draw_star(draw, px + pw - 28, py + 28, 22, 10, (255, 215, 0, 240))

        draw_banner(draw, w, h - banner_h - 10, banner_h, "신나는 학교 축제!", "HAPPY SCHOOL FESTIVAL", (255, 99, 132, 240), (255, 255, 255, 255))

    # 2. 꿈과 희망 (Dream & Hope)
    elif deco_idx == 2:
        balloon_colors = [(255, 182, 193, 235), (176, 224, 230, 235), (255, 255, 204, 235), (221, 160, 221, 235)]
        for i in range(8):
            bx = int(80 + (w - 160) * (i / 7))
            by = 55 if i % 2 == 0 else 85
            draw.ellipse([bx - 32, by - 42, bx + 32, by + 42], fill=balloon_colors[i % len(balloon_colors)])
            draw.line([(bx, by + 42), (bx, by + 90)], fill=(220, 220, 220, 200), width=3)

        for px, py, pw, ph in photos:
            draw_star(draw, px - 18 if px > 100 else px + pw + 18, py + ph // 2, 24, 11, (255, 215, 0, 240))

        draw_banner(draw, w, h - banner_h - 10, banner_h, "꿈을 향해 날아올라!", "DREAM BIG & SHINE", (106, 90, 205, 240), (255, 255, 255, 255))

    # 3. 우정 메모리 (School Memories)
    elif deco_idx == 3:
        tape_color = (255, 235, 150, 225)
        for px, py, pw, ph in photos:
            # Top-left tape
            draw.polygon([(px - 15, py - 10), (px + 45, py - 22), (px + 55, py + 8), (px - 5, py + 20)], fill=tape_color)
            # Bottom-right tape
            draw.polygon([(px + pw - 45, py + ph - 8), (px + pw + 15, py + ph - 20), (px + pw + 25, py + ph + 10), (px + pw - 35, py + ph + 22)], fill=tape_color)
            draw_heart(draw, px + pw - 30, py + 30, 16, (255, 99, 132, 230))

        draw_banner(draw, w, h - banner_h - 10, banner_h, "함께해서 더 소중한 날", "SWEET SCHOOL MEMORIES", (60, 179, 113, 240), (255, 255, 255, 255))

    # 4. 러블리 프렌즈 (Lovely Friends)
    elif deco_idx == 4:
        flowers_pos = [(55, 55), (w - 55, 55), (55, h - 170), (w - 55, h - 170)]
        for fx, fy in flowers_pos:
            draw_flower(draw, fx, fy, 35, (255, 182, 193, 240), (255, 215, 0, 255))

        for px, py, pw, ph in photos:
            draw_heart(draw, px + pw // 2, py - 18 if py > 80 else py + ph + 18, 18, (255, 105, 180, 235))

        draw_banner(draw, w, h - banner_h - 10, banner_h, "우리는 영원한 친구!", "BEST FRIENDS FOREVER", (255, 105, 180, 240), (255, 255, 255, 255))

    # 5. 파이팅 챔피언 (Cheer Up Champion)
    elif deco_idx == 5:
        draw.rectangle([0, 0, w, 45], fill=(218, 165, 32, 240))
        for i in range(5):
            sx = int(120 + (w - 240) * (i / 4))
            draw_star(draw, sx, 65, 25, 12, (255, 215, 0, 240))

        # Medals / Badges
        draw.ellipse([30, h - 160, 130, h - 60], fill=(255, 215, 0, 245))
        draw.ellipse([w - 130, h - 160, w - 30, h - 60], fill=(255, 215, 0, 245))

        draw_banner(draw, w, h - banner_h - 10, banner_h, "오늘의 주인공은 바로 너!", "CHAMPION & CHEER UP", (30, 144, 255, 240), (255, 255, 255, 255))

    return img

generated_files = []
for layout_name in LAYOUTS:
    for idx in range(1, 6):
        filename = f"{layout_name}_deco_{idx:02d}.png"
        filepath = os.path.join(assets_dir, filename)
        img = build_overlay(layout_name, idx)
        img.save(filepath, "PNG")
        generated_files.append((filename, img.size))

print(f"Successfully generated all {len(generated_files)} overlay PNG files with Malgun Gothic font!")
