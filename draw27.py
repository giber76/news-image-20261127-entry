#!/usr/bin/env python3
"""draw27.py — draws the 27 November 2026 front page, 'THE WORLD IN ONE DAY'.

Fresh renderer written 27 Nov 2026 for make.fun news-image-20261127.
Reads the story list below (researched from wire reports of 26-27 Nov
2026), draws a 1024x1024 newspaper front page with Pillow, writes
entry.png next to this file. Deterministic: same input -> same bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 228)
INK = (23, 21, 15)
RED = (158, 27, 27)
GREY = (90, 86, 76)
RULE = (23, 21, 15)
BAND_BG = (232, 228, 214)
SKY_TOP = (38, 48, 66)
SKY_MID = (72, 88, 110)
SKY_LOW = (110, 126, 148)

FD = "/usr/share/fonts/truetype/dejavu"
FN = "/usr/share/fonts/truetype/noto"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def serif_b(size):
    return font(f"{FD}/DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font(f"{FD}/DejaVuSerif.ttf", size)


def serif_i(size):
    for p in (f"{FD}/DejaVuSerif-Italic.ttf",
              f"{FN}/NotoSerif-Italic.ttf",
              f"{FD}/DejaVuSerif.ttf"):
        if os.path.exists(p):
            return font(p, size)
    return font(f"{FD}/DejaVuSerif.ttf", size)


def sans_b(size):
    return font(f"{FD}/DejaVuSans-Bold.ttf", size)


def sans(size):
    return font(f"{FD}/DejaVuSans.ttf", size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK, max_lines=None):
    """Draw wrapped paragraph; returns (lines_used, height)."""
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw.text((x, y + i * leading), ln, font=fnt, fill=color)
    return len(lines), len(lines) * leading


def fit_line(draw, text, fnt, max_w):
    """Truncate with ellipsis to fit one line."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "…", font=fnt) > max_w:
        text = text[:-1]
    return text + "…"


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "THE LEAD  ·  UNITED STATES",
    "headline": "STORM STOPS THE PARADE",
    "deck": ("A nor'easter lashing the East Coast forces the first weather "
             "postponement in the 100-year history of Macy's Thanksgiving "
             "Day Parade. The 100th march moves to Saturday as gusts near "
             "55 mph and flights snarl."),
    "note": ("Philadelphia cancels its parade too — the oldest "
             "Thanksgiving parade in the nation."),
}

BAND = {
    "kicker": "UKRAINE",
    "headline": "Zelenskyy: Russia readying a new attack on the grid",
    "deck": ("Kyiv warns of a major strike on power and heat as winter bites; "
             "EU leaders remain split over a €45bn loan to fund Ukraine "
             "through 2027."),
}

HALF = [
    {"kicker": "EGYPT",
     "headline": "Tanker fire kills 31 on Cairo ring road",
     "deck": ("A fuel truck overturns and explodes on the capital's ring "
              "road, burning dozens of vehicles. MPs demand answers.")},
    {"kicker": "GAZA",
     "headline": "Seven killed in Gaza City strikes",
     "deck": ("Israeli strikes kill seven Palestinians, including a deputy "
              "education minister. Kushner urges Israel to drop its "
              "“permanent war” mindset.")},
]

CARDS = [
    ("NORTH KOREA", "Kim vows a bigger nuclear arsenal",
     "Pyongyang's leader promises an expanded nuclear force and rejects a US offer of talks."),
    ("BRITAIN", "Tube drivers begin eight days of strikes",
     "The first of eight consecutive winter walkouts hits the London Underground."),
    ("SPORT", "Steelers cut Aaron Rodgers",
     "Pittsburgh releases its quarterback after ten starts; Mason Rudolph starts against Denver."),
    ("MARKETS", "Black Friday: essentials lead the rush",
     "Shoppers buy everyday goods as well as gifts, with discounts deeper than last year."),
    ("HONG KONG", "A year on from the tower fire",
     "The city marks the first anniversary of the devastating Tai Po high-rise blaze."),
    ("EUROPE", "Serbia calls a vote for 27 December",
     "A presidential election is set after students won the parliamentary vote."),
    ("PACIFIC", "Australia signs Solomon Islands pact",
     "A sweeping security deal aims to curb Chinese influence in the Pacific."),
    ("WASHINGTON", "US clears F-16 sale to Ukraine",
     "The State Department approves the possible fighter-jet deal for Kyiv."),
    ("ISRAEL", "Netanyahu: trial has “collapsed”",
     "The PM claims his corruption trial is falling apart as judges query the charges."),
]

BRIEFS = [
    ("TRADE", "Vietnam races to close a US deal as 35% tariffs loom"),
    ("MEDIA", "BBC appeals in Trump's Florida defamation case"),
    ("FOOTBALL", "Batumi match halted 30 minutes after police clash with fans"),
    ("SHIPPING", "Singapore and CMA CGM trial cleaner ship fuel"),
    ("SUDAN", "Families return to Khartoum to find homes in ruins"),
    ("IRAQ", "Eight French IS militants jailed for life"),
    ("THAILAND", "Refinery blast injures seven, four seriously"),
    ("BANGLADESH", "Police tear-gas garment workers over pay"),
    ("KENYA", "Court blocks a US-backed Ebola isolation unit"),
    ("TRADE", "UN: world seaborne trade to flatline in 2026"),
    ("GULF", "Two oil tankers strike sea mines off Oman"),
    ("GULF", "Drone attack on Kuwait steel plant kills two Italians"),
    ("UKRAINE", "Ukrainian drones hit a power plant in southern Russia"),
    ("DIPLOMACY", "Trump pressed Putin in China to end “aggression” in Europe"),
    ("GERMANY", "Berlin told to brace for two more tough Trump years"),
    ("EUROPE", "EU budget talks: Polish PM in Brussels as leaders seek a deal"),
    ("ESTONIA", "Tallinn to shut its rail border with Russia"),
    ("EUROPE", "Russia's neighbours quit the landmine ban treaty"),
    ("RUSSIA", "Putin orders a broad AI rollout across Russia"),
    ("COURTS", "Jolie and Pitt settle their French winery lawsuit"),
]

TOTAL_STORIES = 1 + 1 + len(HALF) + len(CARDS) + len(BRIEFS)


# ---------------------------------------------------------------- art panel
def draw_storm_panel(draw, x, y, w, h):
    """Flat illustration: storm sky, rain, skyline, a grounded balloon."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_TOP)
    draw.rectangle([x, y + h // 3, x + w, y + (2 * h) // 3], fill=SKY_MID)
    draw.rectangle([x, y + (2 * h) // 3, x + w, y + h], fill=SKY_LOW)
    # storm clouds
    cloud = (52, 62, 80)
    for cx, cy, cw, ch in [(x + 8, y + 10, 150, 34), (x + 120, y + 2, 180, 30),
                           (x + 250, y + 14, 130, 30), (x + 60, y + 34, 200, 28)]:
        draw.ellipse([cx, cy, cx + cw, cy + ch], fill=cloud)
    # rain
    rain = (170, 190, 208)
    for i in range(46):
        rx = x + 12 + (i * 37) % (w - 24)
        ry = y + 58 + (i * 53) % (h - 110)
        draw.line([rx, ry, rx - 5, ry + 13], fill=rain, width=2)
    # skyline
    base = y + h - 34
    towers = [(0, 62), (42, 92), (96, 70), (140, 108), (196, 78),
              (238, 96), (286, 66), (324, 84)]
    for tx, th in towers:
        draw.rectangle([x + tx, base - th, x + tx + 38, base], fill=(16, 18, 24))
    # lit windows
    win = (232, 196, 90)
    for i in range(40):
        wx = x + 6 + (i * 53) % (w - 14)
        wy = base - 14 - (i * 29) % 78
        draw.rectangle([wx, wy, wx + 4, wy + 5], fill=win)
    # the balloon: big striped ellipse, drooping low, ropes slack
    bx, by, bw, bh = x + 108, y + 48, 150, 104
    draw.ellipse([bx, by, bx + bw, by + bh], fill=(214, 196, 164),
                 outline=(16, 18, 24), width=3)
    for k in range(1, 5):
        lx = bx + k * bw // 5
        draw.arc([bx, by, bx + bw, by + bh], 250, 290, fill=(158, 27, 27))
        draw.line([lx, by + 6, lx, by + bh - 6], fill=(158, 27, 27), width=3)
    draw.ellipse([bx + bw // 2 - 14, by + bh - 12, bx + bw // 2 + 14,
                  by + bh + 8], fill=(158, 27, 27), outline=(16, 18, 24), width=2)
    # slack ropes down to the street
    draw.line([bx + 30, by + bh, bx + 8, base], fill=(16, 18, 24), width=2)
    draw.line([bx + bw - 30, by + bh, bx + bw + 6, base], fill=(16, 18, 24), width=2)
    # caption strip
    cap_h = 46
    draw.rectangle([x, y + h - cap_h, x + w, y + h], fill=(16, 18, 24))
    draw.text((x + 12, y + h - cap_h + 6), "THE 100TH PARADE, GROUNDED",
              font=sans_b(14), fill=(247, 242, 228))
    draw.text((x + 12, y + h - cap_h + 26),
              "Balloons deflated Wednesday — back Saturday 8:30 a.m.",
              font=sans(11), fill=(200, 205, 214))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26
    CW = W - 2 * M  # 972

    # ---- masthead ----
    y = 20
    d.rectangle([M, y, W - M, y + 4], fill=RULE)
    y += 12
    mast = "THE WORLD IN ONE DAY"
    mf = serif_b(48)
    d.text(((W - d.textlength(mast, font=mf)) / 2, y), mast, font=mf, fill=INK)
    y += 62
    d.rectangle([M, y, W - M, y + 1], fill=RULE)
    y += 8
    left = "FRIDAY, 27 NOVEMBER 2026"
    mid = "ONE DAY  ·  ONE PAGE  ·  THE WORLD'S NEWS"
    right = f"{TOTAL_STORIES} STORIES"
    d.text((M, y), left, font=sans_b(15), fill=INK)
    d.text(((W - d.textlength(mid, font=sans(14))) / 2, y + 1), mid,
           font=sans(14), fill=GREY)
    d.text((W - M - d.textlength(right, font=sans_b(15)), y), right,
           font=sans_b(15), fill=RED)
    y += 24
    d.rectangle([M, y, W - M, y + 3], fill=RULE)
    y += 10

    # ---- lead + art ----
    lead_x, lead_w = M, 620
    art_x, art_w = M + 636, 336
    top = y
    d.text((lead_x, top), LEAD["kicker"], font=sans_b(14), fill=RED)
    hl = serif_b(43)
    n, hh = para(d, lead_x, top + 22, LEAD["headline"], hl, lead_w, 46)
    ly = top + 22 + hh + 6
    d.rectangle([lead_x, ly, lead_x + lead_w, ly + 1], fill=GREY)
    ly += 10
    _, dh = para(d, lead_x, ly, LEAD["deck"], serif(16), lead_w, 21,
                 max_lines=6)
    ly += dh + 8
    para(d, lead_x, ly, LEAD["note"], serif_i(14), lead_w, 19, color=GREY)
    draw_storm_panel(d, art_x, top, art_w, 224)
    y = top + 224 + 10

    # ---- Ukraine band ----
    band_h = 54
    d.rectangle([M, y, W - M, y + band_h], fill=BAND_BG)
    d.rectangle([M, y, M + 6, y + band_h], fill=RED)
    bx = M + 18
    d.text((bx, y + 6), BAND["kicker"], font=sans_b(12), fill=RED)
    d.text((bx + 92, y + 5), BAND["headline"], font=serif_b(21), fill=INK)
    para(d, bx, y + 32, BAND["deck"], serif(13), CW - 18, 17, color=GREY,
         max_lines=1)
    y += band_h + 10

    # ---- half leads ----
    half_w = (CW - 12) // 2
    half_h = 88
    for i, s in enumerate(HALF):
        hx = M + i * (half_w + 12)
        d.rectangle([hx, y, hx + half_w, y + half_h], outline=RULE, width=1)
        d.text((hx + 10, y + 7), s["kicker"], font=sans_b(12), fill=RED)
        para(d, hx + 10, y + 26, s["headline"], serif_b(19), half_w - 20, 23,
             max_lines=1)
        para(d, hx + 10, y + 52, s["deck"], serif(13), half_w - 20, 17,
             color=GREY, max_lines=2)
    y += half_h + 10

    # ---- medium cards: 3 cols x 3 rows ----
    col_w = (CW - 24) // 3
    row_h = 90
    for r in range(3):
        for c in range(3):
            k, head, deck = CARDS[r * 3 + c]
            cx = M + c * (col_w + 12)
            cy = y + r * row_h
            if c:
                d.line([cx - 6, cy + 2, cx - 6, cy + row_h - 10], fill=(200, 194, 178))
            d.text((cx, cy), k, font=sans_b(11), fill=RED)
            para(d, cx, cy + 17, head, serif_b(15), col_w, 19, max_lines=2)
            para(d, cx, cy + 57, deck, serif(12), col_w, 16, color=GREY,
                 max_lines=2)
        if r < 2:
            d.line([M, y + (r + 1) * row_h - 8, W - M, y + (r + 1) * row_h - 8],
                   fill=(200, 194, 178))
    y += 3 * row_h + 2

    # ---- briefs ----
    d.rectangle([M, y, W - M, y + 2], fill=RULE)
    y += 7
    d.text((M, y), "THE REST OF THE DAY", font=sans_b(13), fill=INK)
    d.text((W - M - d.textlength("IN BRIEF", font=sans(12)), y + 1),
           "IN BRIEF", font=sans(12), fill=GREY)
    y += 22
    bcol_w = (CW - 24) // 2
    rows = (len(BRIEFS) + 1) // 2
    for i, (k, t) in enumerate(BRIEFS):
        col, row = i % 2, i // 2
        bx = M + col * (bcol_w + 24)
        by = y + row * 15
        line = f"▪ {k} — {t}"
        line = fit_line(d, line, sans(12), bcol_w)
        d.text((bx, by), line, font=sans(12), fill=INK)
    y += rows * 15 + 6

    # ---- footer ----
    d.rectangle([M, y, W - M, y + 2], fill=RULE)
    y += 7
    foot = ("Compiled from wire reports of 26–27 November 2026  ·  "
            "THE WORLD IN ONE DAY  ·  make.fun")
    d.text((M, y), foot, font=sans(11), fill=GREY)
    pg = "27 NOV 2026 — PAGE 1"
    d.text((W - M - d.textlength(pg, font=sans_b(11)), y), pg,
           font=sans_b(11), fill=GREY)
    y += 18
    print(f"final y={y} (page {H}), stories={TOTAL_STORIES}")
    assert y <= H - 8, f"overflow: final y {y}"

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
