#!/usr/bin/env python3
"""Sum up 4 December 2026 world news in one image.

Draws an original 1024x1024 infographic with Pillow and writes it to
/output/entry.png (falling back to ./output/entry.png when /output is not
writable). No network, no randomness: every run writes the same bytes.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 27, 46)
RED = (192, 57, 43)
CREAM = (247, 243, 232)
INK = (24, 28, 36)
MUTED = (92, 100, 112)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, color):
    if kind == "chip":
        d.rounded_rectangle([x, y, x + 54, y + 54], 8, outline=color, width=5)
        d.rectangle([x + 17, y + 17, x + 37, y + 37], fill=color)
        for i in range(3):
            p = x + 10 + i * 17
            d.line([p, y - 8, p, y], fill=color, width=5)
            d.line([p, y + 54, p, y + 62], fill=color, width=5)
    elif kind == "chart":
        d.line([x, y + 48, x + 18, y + 30, x + 32, y + 38, x + 54, y + 8], fill=color, width=6)
        d.polygon([(x + 54, y + 2), (x + 54, y + 20), (x + 40, y + 8)], fill=color)
        d.line([x, y + 54, x + 56, y + 54], fill=color, width=4)
    elif kind == "alert":
        d.polygon([(x + 27, y), (x + 54, y + 50), (x, y + 50)], outline=color, width=5)
        d.rectangle([x + 24, y + 20, x + 30, y + 36], fill=color)
        d.ellipse([x + 24, y + 40, x + 30, y + 46], fill=color)
    elif kind == "home":
        d.polygon([(x + 27, y), (x + 56, y + 26), (x + 46, y + 26), (x + 46, y + 54),
                   (x + 8, y + 54), (x + 8, y + 26), (x - 2, y + 26)], outline=color, width=5)
        d.rectangle([x + 22, y + 36, x + 32, y + 54], fill=color)


def card(d, x, y, w, h, accent, kicker, headline, body, source, icon):
    d.rounded_rectangle([x, y, x + w, y + h], 18, fill=CREAM)
    d.rounded_rectangle([x, y, x + w, y + 64], 18, fill=accent)
    d.rectangle([x, y + 40, x + w, y + 64], fill=accent)
    d.text((x + 24, y + 16), kicker, font=font(BOLD, 25), fill=WHITE)
    draw_icon(d, icon, x + w - 82, y + 82, accent)
    hy = y + 86
    for line in wrap(d, headline, font(BOLD, 37), w - 130):
        d.text((x + 24, hy), line, font=font(BOLD, 37), fill=INK)
        hy += 44
    by = hy + 8
    for line in wrap(d, body, font(REG, 22), w - 48):
        d.text((x + 24, by), line, font=font(REG, 22), fill=INK)
        by += 28
    d.text((x + 24, y + h - 38), source, font=font(BOLD, 20), fill=MUTED)


def build():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 150], fill=RED)
    d.text((36, 34), "WORLD NEWS", font=font(BOLD, 76), fill=WHITE)
    date = "FRI 4 DEC 2026"
    dw = d.textlength(date, font=font(BOLD, 34))
    d.text((W - 36 - dw, 58), date, font=font(BOLD, 34), fill=WHITE)
    d.text((38, 168), "One image. Four verified stories. AI rules, markets, India, and a homecoming.",
           font=font(REG, 25), fill=(205, 214, 226))

    cw, ch = 452, 352
    x1, x2 = 36, 536
    y1, y2 = 216, 592

    card(d, x1, y1, cw, ch, (31, 95, 153), "AI GOVERNANCE",
         "AI rules take shape",
         "US officials met SpaceX, Google, Meta, Nvidia, OpenAI and Anthropic. Safety auditors due 31 Dec 2026; board review by 31 Jan 2027.",
         "Source: Reuters, 4 Dec", "chip")

    card(d, x2, y1, cw, ch, (18, 122, 90), "MARKETS",
         "Asia rises; Bitcoin slides",
         "Asian shares gained as AI fears calmed. Bitcoin fell 2.5% to $52,358, its lowest in two years, ahead of US jobs data.",
         "Source: Reuters, 4 Dec", "chart")

    card(d, x1, y2, cw, ch, (176, 84, 24), "INDIA",
         "Fake liquor kills at least 15",
         "Odisha officials said at least 15 died and 21 were hospitalised after suspected fake liquor. Seven were detained.",
         "Source: Reuters, 4 Dec", "alert")

    card(d, x2, y2, cw, ch, (106, 74, 148), "REPATRIATION",
         "Home after 134 years",
         "Six Indigenous people from French Guiana and Suriname, once exhibited in Paris 'human zoos', return home.",
         "Source: AP, 4 Dec", "home")

    d.text((38, 968), "Original infographic drawn in code. No third-party photos.",
           font=font(REG, 22), fill=(160, 172, 188))
    return img


def main():
    img = build()
    try:
        os.makedirs("/output", exist_ok=True)
        img.save("/output/entry.png", format="PNG", optimize=False)
        print("entry.png written to /output/entry.png")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        img.save(os.path.join(out_dir, "entry.png"), format="PNG", optimize=False)
        print("entry.png written to output/entry.png")


if __name__ == "__main__":
    main()
