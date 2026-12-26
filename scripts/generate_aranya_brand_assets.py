import base64
from io import BytesIO
import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('public/images', exist_ok=True)
os.makedirs('app', exist_ok=True)
os.makedirs('data', exist_ok=True)


def cubic_bezier(p0, p1, p2, p3, steps=30):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        mt = 1 - t
        x = mt**3 * p0[0] + 3 * mt**2 * t * p1[0] + 3 * mt * t**2 * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt**2 * t * p1[1] + 3 * mt * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def create_emblem(size=512):
    S = size * 4
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    pad = int(S * 0.04)
    # Dark espresso circular crest badge with warm gold rim
    draw.ellipse(
        [pad, pad, S - pad, S - pad],
        fill=(26, 15, 9, 255),
        outline=(229, 168, 85, 255),
        width=max(4, int(S * 0.032)),
    )

    cx, cy = S / 2.0, S / 2.0

    # Subtle inner growth ring
    ring_r = S * 0.37
    ring_w = max(2, int(S * 0.015))
    for deg in range(0, 360, 20):
        draw.arc(
            [cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r],
            start=deg,
            end=deg + 11,
            fill=(229, 168, 85, 130),
            width=ring_w,
        )

    # Smooth wooden bowl silhouette in warm gold
    bowl_rx = S * 0.255
    bowl_ry = S * 0.23
    bowl_top_y = cy + S * 0.015
    bowl_box = [cx - bowl_rx, bowl_top_y - bowl_ry, cx + bowl_rx, bowl_top_y + bowl_ry]
    draw.chord(
        bowl_box,
        start=0,
        end=180,
        fill=(95, 58, 28, 255),
        outline=(229, 168, 85, 255),
        width=max(3, int(S * 0.032)),
    )

    # Central stem
    stem_w = max(3, int(S * 0.026))
    draw.line(
        [(cx, bowl_top_y), (cx, cy - S * 0.23)],
        fill=(250, 245, 238, 255),
        width=stem_w,
    )

    # Smooth curved Left Leaf (gold)
    # Mapped from 48x48 viewBox centered at 24,24 -> scale = S / 48
    sc = S / 48.0
    p0 = (24 * sc, 21.5 * sc)
    tip = (14.5 * sc, 13 * sc)
    left_pts = (
        cubic_bezier(p0, (20 * sc, 21 * sc), (15.5 * sc, 18 * sc), tip)
        + cubic_bezier(tip, (19.5 * sc, 12.2 * sc), (23.2 * sc, 16 * sc), p0)
    )
    draw.polygon(left_pts, fill=(229, 168, 85, 255))

    # Smooth curved Right Leaf (warm ivory)
    p0_r = (24 * sc, 18.8 * sc)
    tip_r = (33.5 * sc, 10.5 * sc)
    right_pts = (
        cubic_bezier(p0_r, (28.5 * sc, 18 * sc), (32.5 * sc, 15 * sc), tip_r)
        + cubic_bezier(tip_r, (28.2 * sc, 10 * sc), (24.6 * sc, 13.5 * sc), p0_r)
    )
    draw.polygon(right_pts, fill=(250, 245, 238, 245))

    return img.resize((size, size), Image.Resampling.LANCZOS)


def create_horizontal_logo():
    W, H = 900, 260
    logo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    emblem = create_emblem(210)
    logo.paste(emblem, (20, 25), emblem)

    draw = ImageDraw.Draw(logo)
    font_dir = 'C:/Windows/Fonts'
    title_font = ImageFont.truetype(os.path.join(font_dir, 'georgiab.ttf'), 92)
    sub_font = ImageFont.truetype(os.path.join(font_dir, 'arialbd.ttf'), 28)

    draw.text((262, 55), "ARANYA", font=title_font, fill=(250, 245, 238, 255))
    draw.text((266, 164), "W O O D C R A F T   S T U D I O", font=sub_font, fill=(229, 168, 85, 255))
    return logo


emblem_512 = create_emblem(512)
emblem_512.save('public/images/logo-icon.png', format='PNG', optimize=True)

emblem_192 = emblem_512.resize((192, 192), Image.Resampling.LANCZOS)
emblem_192.save('public/icon.png', format='PNG', optimize=True)
emblem_192.save('app/icon.png', format='PNG', optimize=True)

emblem_180 = emblem_512.resize((180, 180), Image.Resampling.LANCZOS)
emblem_180.save('public/apple-touch-icon.png', format='PNG', optimize=True)
emblem_180.save('app/apple-icon.png', format='PNG', optimize=True)

emblem_512.save('public/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
emblem_512.save('app/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])

emblem_32 = emblem_512.resize((32, 32), Image.Resampling.LANCZOS)
buf = BytesIO()
emblem_32.save(buf, format='PNG', optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode('utf-8')
with open('data/favicon-base64.ts', 'w', encoding='utf-8') as f:
    f.write(f'export const FAVICON_DATA_URI = "data:image/png;base64,{b64}";\n')

h_logo = create_horizontal_logo()
h_logo.save('public/images/logo.webp', format='WEBP', quality=95)
h_logo.save('public/logo.webp', format='WEBP', quality=95)

print("Refined Aranya Woodcraft brand icons and logos saved!")
