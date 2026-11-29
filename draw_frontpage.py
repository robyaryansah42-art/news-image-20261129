#!/usr/bin/env python3
"""Draw THE WORLD TODAY — a one-page newspaper front page summing up
Sunday 29 November 2026, and save it as a 1024x1024 PNG.

Everything is drawn from scratch with Pillow primitives: no photos, no
downloaded art, no system date or time. The news text is fixed in this
file, so the output is byte-identical on every run.

Usage: python3 draw_frontpage.py [output-path]   (default: entry.png)
"""

import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
RED = (172, 32, 32)
GREY = (96, 92, 84)
LIGHT_LINE = (150, 144, 132)
YELLOW = (232, 178, 44)
BLUE = (38, 84, 138)
GREEN = (46, 125, 62)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; returns y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- illustrations
def draw_ballot(draw, x, y, s):
    """Ballot box with a ballot paper, in Spanish red and yellow."""
    # ballot paper sticking out of the slot
    draw.polygon([(x + 0.42 * s, y + 0.05 * s), (x + 0.72 * s, y + 0.05 * s),
                  (x + 0.68 * s, y + 0.34 * s), (x + 0.46 * s, y + 0.34 * s)],
                 fill=(255, 255, 255), outline=INK, width=3)
    draw.line([(x + 0.50 * s, y + 0.26 * s), (x + 0.56 * s, y + 0.31 * s),
               (x + 0.66 * s, y + 0.13 * s)], fill=RED, width=5)
    # box
    draw.rectangle([x, y + 0.34 * s, x + s, y + 0.92 * s], fill=RED, outline=INK, width=3)
    draw.rectangle([x, y + 0.52 * s, x + s, y + 0.66 * s], fill=YELLOW, outline=INK, width=2)
    draw.rectangle([x, y + 0.66 * s, x + s, y + 0.80 * s], fill=RED, outline=INK, width=2)
    # slot
    draw.rectangle([x + 0.30 * s, y + 0.30 * s, x + 0.70 * s, y + 0.36 * s], fill=INK)


def draw_sun_vote(draw, x, y, s):
    """Rising sun over a checked ballot."""
    cx, cy, r = x + 0.5 * s, y + 0.38 * s, 0.30 * s
    for i in range(8):
        import math
        a = math.pi * i / 4
        draw.line([(cx + math.cos(a) * (r + 4), cy + math.sin(a) * (r + 4)),
                   (cx + math.cos(a) * (r + 16), cy + math.sin(a) * (r + 16))],
                  fill=YELLOW, width=4)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YELLOW, outline=INK, width=3)
    draw.rectangle([x + 0.12 * s, y + 0.68 * s, x + 0.88 * s, y + 0.95 * s],
                   fill=(255, 255, 255), outline=INK, width=3)
    draw.line([(x + 0.24 * s, y + 0.86 * s), (x + 0.34 * s, y + 0.91 * s),
               (x + 0.52 * s, y + 0.76 * s)], fill=GREEN, width=5)


def draw_tanker(draw, x, y, s):
    """Oil tanker on waves with a flame above the bow."""
    # flame
    fx, fy = x + 0.68 * s, y + 0.06 * s
    draw.polygon([(fx, fy + 0.22 * s), (fx + 0.10 * s, fy + 0.10 * s),
                  (fx + 0.16 * s, fy + 0.24 * s), (fx + 0.08 * s, fy + 0.30 * s)],
                 fill=(230, 90, 20), outline=INK, width=2)
    # hull
    draw.polygon([(x + 0.05 * s, y + 0.45 * s), (x + 0.95 * s, y + 0.45 * s),
                  (x + 0.88 * s, y + 0.68 * s), (x + 0.12 * s, y + 0.68 * s)],
                 fill=(60, 60, 66), outline=INK, width=3)
    # containers
    draw.rectangle([x + 0.18 * s, y + 0.28 * s, x + 0.38 * s, y + 0.45 * s],
                   fill=BLUE, outline=INK, width=2)
    draw.rectangle([x + 0.42 * s, y + 0.28 * s, x + 0.62 * s, y + 0.45 * s],
                   fill=RED, outline=INK, width=2)
    # bridge tower
    draw.rectangle([x + 0.70 * s, y + 0.22 * s, x + 0.84 * s, y + 0.45 * s],
                   fill=(240, 240, 240), outline=INK, width=2)
    # waves
    for i, wy in enumerate((0.74, 0.84)):
        for k in range(4):
            wx = x + (0.05 + 0.24 * k) * s
            draw.arc([wx, y + wy * s, wx + 0.20 * s, y + (wy + 0.10) * s],
                     start=180, end=360, fill=BLUE, width=4)


def draw_school(draw, x, y, s):
    """A small schoolhouse under a grey smoke cloud."""
    # smoke cloud
    for cx, cy, r in ((0.30, 0.16, 0.13), (0.48, 0.10, 0.16), (0.66, 0.16, 0.13)):
        draw.ellipse([x + (cx - r) * s, y + (cy - r) * s,
                      x + (cx + r) * s, y + (cy + r) * s],
                     fill=(150, 148, 142), outline=INK, width=2)
    # house
    draw.polygon([(x + 0.08 * s, y + 0.55 * s), (x + 0.50 * s, y + 0.32 * s),
                  (x + 0.92 * s, y + 0.55 * s)], fill=RED, outline=INK, width=3)
    draw.rectangle([x + 0.16 * s, y + 0.55 * s, x + 0.84 * s, y + 0.92 * s],
                   fill=(250, 246, 236), outline=INK, width=3)
    draw.rectangle([x + 0.44 * s, y + 0.70 * s, x + 0.56 * s, y + 0.92 * s],
                   fill=(120, 84, 50), outline=INK, width=2)
    draw.rectangle([x + 0.24 * s, y + 0.62 * s, x + 0.34 * s, y + 0.72 * s],
                   fill=BLUE, outline=INK, width=2)
    draw.rectangle([x + 0.66 * s, y + 0.62 * s, x + 0.76 * s, y + 0.72 * s],
                   fill=BLUE, outline=INK, width=2)


def draw_candle(draw, x, y, s):
    """A remembrance candle over low hills."""
    draw.arc([x, y + 0.72 * s, x + 0.5 * s, y + 0.95 * s], 180, 360, fill=GREEN, width=4)
    draw.arc([x + 0.5 * s, y + 0.72 * s, x + s, y + 0.95 * s], 180, 360, fill=GREEN, width=4)
    draw.rectangle([x + 0.40 * s, y + 0.42 * s, x + 0.60 * s, y + 0.86 * s],
                   fill=(255, 255, 255), outline=INK, width=3)
    draw.polygon([(x + 0.50 * s, y + 0.10 * s), (x + 0.60 * s, y + 0.30 * s),
                  (x + 0.50 * s, y + 0.40 * s), (x + 0.40 * s, y + 0.30 * s)],
                 fill=YELLOW, outline=INK, width=2)
    draw.line([(x + 0.50 * s, y + 0.40 * s), (x + 0.50 * s, y + 0.44 * s)], fill=INK, width=2)


def draw_tennis(draw, x, y, s):
    """A tennis ball and a court line."""
    cx, cy, r = x + 0.5 * s, y + 0.42 * s, 0.34 * s
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 204, 60), outline=INK, width=3)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=300, end=60, fill=(255, 255, 255), width=5)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=120, end=240, fill=(255, 255, 255), width=5)
    draw.line([(x + 0.05 * s, y + 0.90 * s), (x + 0.95 * s, y + 0.90 * s)], fill=INK, width=3)
    draw.line([(x + 0.05 * s, y + 0.90 * s), (x + 0.05 * s, y + 0.80 * s)], fill=INK, width=3)


def draw_bag(draw, x, y, s):
    """A shopping bag with a percent tag."""
    draw.polygon([(x + 0.18 * s, y + 0.30 * s), (x + 0.82 * s, y + 0.30 * s),
                  (x + 0.90 * s, y + 0.92 * s), (x + 0.10 * s, y + 0.92 * s)],
                 fill=BLUE, outline=INK, width=3)
    draw.arc([x + 0.32 * s, y + 0.08 * s, x + 0.68 * s, y + 0.44 * s], 180, 360, fill=INK, width=4)
    draw.ellipse([x + 0.58 * s, y + 0.52 * s, x + 0.90 * s, y + 0.84 * s],
                 fill=YELLOW, outline=INK, width=2)
    draw.text((x + 0.64 * s, y + 0.56 * s), "%", font=font(SANS_B, int(0.26 * s)), fill=INK)


# ------------------------------------------------------------------- stories
LEAD = {
    "kicker": "SPAIN  —  ELECTION DAY",
    "headline": "SPAIN VOTES IN SNAP ELECTION",
    "body": ("Spaniards vote today in a snap general election for all 350 seats in "
             "Congress. Polls put the conservative People's Party first at about 31%, "
             "ahead of the Socialists on about 29%, with Vox third near 18%. A "
             "PP-Vox majority would end eight years of Pedro Sanchez's rule and could "
             "put the far right in government for the first time since Franco. "
             "Polls close at 20:00 CET."),
}

PANELS = [
    {
        "kicker": "TAIWAN",
        "headline": "KMT WINS, NUCLEAR YES",
        "body": ("The opposition KMT took 11 of 22 mayor and county posts. "
                 "Voters also backed nuclear power: 62% yes, 7.43m to 4.56m."),
        "art": draw_sun_vote,
    },
    {
        "kicker": "STRAIT OF HORMUZ",
        "headline": "TANKERS HIT BY MINES",
        "body": ("Two tankers exploded and caught fire after hitting mines near "
                 "Khasab, Iran's Revolutionary Guard navy said."),
        "art": draw_tanker,
    },
    {
        "kicker": "AFGHANISTAN",
        "headline": "SCHOOL BLAST KILLS 10",
        "body": ("An explosion at a mining-explosives depot beside a school in "
                 "Asadabad, Kunar, killed 10 and wounded 110, most of them "
                 "children."),
        "art": draw_school,
    },
    {
        "kicker": "MYANMAR",
        "headline": "AIRSTRIKES KILL ABOUT 60 IN 3 DAYS",
        "body": ("Witnesses say three days of airstrikes killed about 60 people, "
                 "including 21 at a wedding venue in Moe Bye, five of them "
                 "children."),
        "art": draw_candle,
    },
    {
        "kicker": "DAVIS CUP",
        "headline": "SPAIN INTO THE FINAL, 2-0",
        "body": ("Spain beat Great Britain 2-0 in Bologna. Carlos Alcaraz beat "
                 "Arthur Fery 6-2, 6-1, and Rafael Jodar beat Cameron Norrie "
                 "6-2, 7-5."),
        "art": draw_tennis,
    },
    {
        "kicker": "MARKETS & LIFE",
        "headline": "BLACK FRIDAY: $13.1BN ONLINE",
        "body": ("US online spending rose 11% to a record $13.1bn on Black "
                 "Friday, Adobe said. And the 100th Macy's parade stepped off "
                 "a day late, after a Thanksgiving storm."),
        "art": draw_bag,
    },
]

FOOTER = ("Reporting: Reuters, BBC, AP, The Hindu, El Pais  •  "
          "All events of Sunday 29 November 2026  •  THE WORLD TODAY")


def draw_panel(draw, x, y, w, h, story):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.text((x + 12, y + 10), story["kicker"], font=font(SANS_B, 17), fill=RED)
    hy = y + 36
    for line in wrap(draw, story["headline"], font(SERIF_B, 23), w - 24):
        draw.text((x + 12, hy), line, font=font(SERIF_B, 23), fill=INK)
        hy += 27
    ay = hy + 8
    story["art"](draw, x + 12, ay, 80)
    para(draw, x + 104, ay + 2, story["body"], font(SANS, 15), w - 116, 19)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer frame
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)

    # ---- masthead
    hline(d, 30, W - 30, 26, 3)
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 84)
    d.text(((W - d.textlength(title, font=tf)) / 2, 34), title, font=tf, fill=INK)
    hline(d, 30, W - 30, 128, 2)
    date = "SUNDAY, 29 NOVEMBER 2026"
    df = font(SANS_B, 27)
    d.text(((W - d.textlength(date, font=df)) / 2, 140), date, font=df, fill=RED)
    sub = "Six stories that defined the day — from Madrid to Taipei, Hormuz to Kunar"
    sf = font(SERIF_I, 21)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 176), sub, font=sf, fill=GREY)
    hline(d, 30, W - 30, 204, 3)

    # ---- lead story: Spain
    lx, ly = 30, 218
    d.text((lx, ly), LEAD["kicker"], font=font(SANS_B, 21), fill=RED)
    hy = ly + 30
    for line in wrap(d, LEAD["headline"], font(SERIF_B, 40), W - 60):
        d.text((lx, hy), line, font=font(SERIF_B, 40), fill=INK)
        hy += 46
    para(d, lx, hy + 6, LEAD["body"], font(SANS, 19), 620, 26)
    draw_ballot(d, 720, 300, 180)
    hline(d, 30, W - 30, 486, 2)

    # ---- two rows of three panels
    cols = [30, 350, 670]
    pw, ph = 304, 238
    for row in range(2):
        for col in range(3):
            draw_panel(d, cols[col], 500 + row * 252, pw, ph, PANELS[row * 3 + col])

    # ---- footer
    hline(d, 30, W - 30, 994, 2)
    ff = font(SANS, 12)
    d.text(((W - d.textlength(FOOTER, font=ff)) / 2, 999), FOOTER, font=ff, fill=GREY)

    img.save(out, format="PNG")
    print(f"wrote {out} ({W}x{H})")


if __name__ == "__main__":
    main()
