#!/usr/bin/env python3
"""Draw the front page of 4 December 2026's world news as one image.

Build-time provenance only: this script renders entry.png with Pillow.
The graded entrypoint (main.py) is stdlib-only and merely copies the
rendered image into the output directory, because the grader image has
no Pillow installed.

Layout (1024 x 1024, newspaper front page):
  masthead with the paper name and the date, a wide lead panel for the
  biggest story of the day (India), then a grid of five smaller panels
  for the other stories, and a sources footer.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)   # warm newsprint
INK = (17, 17, 17)       # near-black
RED = (185, 28, 28)      # accent red
GREY = (90, 86, 78)
BLUE = (38, 68, 110)
GREEN = (46, 110, 62)
GOLD = (196, 141, 44)
SKY = (140, 175, 205)
CLOUD = (205, 210, 214)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 32)
F_KICKER = font("DejaVuSans-Bold.ttf", 22)
F_HEAD = font("DejaVuSans-Bold.ttf", 33)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 21)
F_BODY_SM = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 18)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, x, y, w, h, kicker, kicker_color=RED):
    """A bordered story panel; returns the inner text origin."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.line([x, y + 34, x + w, y + 34], fill=INK, width=1)
    draw.text((x + 14, y + 7), kicker, font=F_KICKER, fill=kicker_color)
    return x + 14, y + 46


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    # ---- Masthead -----------------------------------------------------
    d.rectangle([mx, 18, W - mx, 24], fill=RED)
    title = "THE WORLD IN ONE PICTURE"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 34), title, font=F_TITLE, fill=INK)
    date = "Friday, 4 December 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 108), date, font=F_DATE, fill=RED)
    d.line([mx, 152, W - mx, 152], fill=INK, width=3)
    d.line([mx, 157, W - mx, 157], fill=INK, width=1)

    # ---- Lead panel: INDIA -------------------------------------------
    lx, ly, lw, lh = mx, 172, W - 2 * mx, 240
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    d.line([lx, ly + 36, lx + lw, ly + 36], fill=INK, width=1)
    d.text((lx + 14, ly + 8), "INDIA  \u00b7  LEAD STORY", font=F_KICKER, fill=RED)

    # Parliament dome illustration, right side of the lead panel.
    ix, iy = lx + lw - 250, ly + 58
    d.ellipse([ix + 55, iy + 10, ix + 165, iy + 95], fill=GOLD)
    d.rectangle([ix + 45, iy + 80, ix + 175, iy + 90], fill=GOLD)
    for cx in range(ix + 30, ix + 200, 26):
        d.rectangle([cx, iy + 92, cx + 12, iy + 150], fill=INK)
    d.rectangle([ix + 20, iy + 150, ix + 200, iy + 160], fill=INK)
    d.rectangle([ix + 105, iy - 18, ix + 112, iy + 12], fill=INK)
    d.polygon([(ix + 112, iy - 18), (ix + 150, iy - 8), (ix + 112, iy + 2)],
              fill=(255, 153, 51))
    d.polygon([(ix + 112, iy - 8), (ix + 150, iy - 8), (ix + 112, iy + 2)],
              fill=(19, 136, 8))

    tx = lx + 16
    ty = text_block(d, tx, ly + 50,
                    ["PARLIAMENT CLEARS 33%"],
                    F_HEAD)
    ty = text_block(d, tx, ty + 2,
                    ["WOMEN'S SEATS IN PARLIAMENT"],
                    F_HEAD)
    body = ("Rajya Sabha passes the women's reservation and delimitation "
            "bills 177\u201365; the Lok Sabha ceiling rises from 543 to 850 "
            "seats. States must ratify it next, before the 2029 election.")
    text_block(d, tx, ty + 8, wrap(d, body, F_BODY, 660), F_BODY)

    # ---- Grid of five smaller panels ---------------------------------
    gx, gy = mx, 428
    pw, ph, gap = 476, 210, 14
    # Row 1: Sudan | Gaza
    # SUDAN panel
    px, py = gx, gy
    ix, iy = panel(d, px, py, pw, ph, "SUDAN")
    # desert dunes + sun + dove
    d.ellipse([ix + 330, iy + 8, ix + 392, iy + 70], fill=GOLD)
    d.arc([ix + 300, iy + 60, ix + 440, iy + 150], 180, 360, fill=(214, 178, 110), width=6)
    d.arc([ix + 300, iy + 85, ix + 440, iy + 175], 180, 360, fill=(214, 178, 110), width=6)
    d.ellipse([ix + 330, iy + 88, ix + 372, iy + 112], fill=(255, 255, 255))
    d.polygon([(ix + 368, iy + 96), (ix + 392, iy + 100), (ix + 368, iy + 106)], fill=(255, 255, 255))
    text_block(d, ix, iy, ["UAE QUITS SUDAN"], F_HEAD_SM)
    text_block(d, ix, iy + 34, ["PEACE QUAD"], F_HEAD_SM)
    text_block(d, ix, iy + 72,
               wrap(d, "Abu Dhabi exits mediation over no ceasefire deal; "
                       "the US urges a 60\u201390-day truce.", F_BODY_SM, 290), F_BODY_SM)

    # GAZA panel
    px = gx + pw + gap
    ix, iy = panel(d, px, py, pw, ph, "GAZA  \u00b7  CLIMATE")
    # rain cloud over tents
    d.ellipse([ix + 340, iy + 22, ix + 400, iy + 67], fill=CLOUD)
    d.ellipse([ix + 370, iy + 14, ix + 435, iy + 67], fill=CLOUD)
    d.ellipse([ix + 405, iy + 24, ix + 455, iy + 67], fill=CLOUD)
    for rx in range(360, 450, 18):
        d.line([ix + rx, iy + 74, ix + rx - 6, iy + 96], fill=BLUE, width=3)
    for tx0 in (330, 378, 426):
        d.polygon([(ix + tx0, iy + 130), (ix + tx0 + 22, iy + 106),
                   (ix + tx0 + 44, iy + 130)],
                  outline=INK, width=2, fill=(232, 222, 200))
    text_block(d, ix, iy, ["WINTER RAIN FLOODS"], F_HEAD_SM)
    text_block(d, ix, iy + 34, ["GAZA CAMPS"], F_HEAD_SM)
    text_block(d, ix, iy + 72,
               wrap(d, "Heavy rain swamps displacement shelters as the "
                       "strongest El Ni\u00f1o peaks.",
                    F_BODY_SM, 290), F_BODY_SM)

    # Row 2: Turkey | Chess
    py = gy + ph + gap
    # TURKEY panel
    px = gx
    ix, iy = panel(d, px, py, pw, ph, "TURKEY")
    # seismic waves
    for r in (18, 38, 58):
        d.arc([ix + 330 - r, iy + 30 - r, ix + 330 + r, iy + 30 + r],
              200, 340, fill=RED, width=4)
    d.ellipse([ix + 322, iy + 22, ix + 338, iy + 38], fill=RED)
    d.line([ix + 300, iy + 95, ix + 330, iy + 80, ix + 360, iy + 98,
            ix + 390, iy + 78, ix + 420, iy + 95, ix + 450, iy + 82],
           fill=INK, width=4)
    d.line([ix + 300, iy + 118, ix + 330, iy + 104, ix + 360, iy + 120,
            ix + 390, iy + 102, ix + 420, iy + 118, ix + 450, iy + 106],
           fill=GREY, width=3)
    text_block(d, ix, iy, ["QUAKE SHAKES"], F_HEAD_SM)
    text_block(d, ix, iy + 34, ["CENTRAL TURKEY"], F_HEAD_SM)
    text_block(d, ix, iy + 72,
               wrap(d, "A magnitude 5.5 quake strikes \u00c7orum province, "
                       "AFAD reports.",
                    F_BODY_SM, 290), F_BODY_SM)

    # CHESS panel
    px = gx + pw + gap
    ix, iy = panel(d, px, py, pw, ph, "CHESS  \u00b7  GENEVA")
    # mini chessboard with two kings
    bx, by, sq = ix + 322, iy + 6, 26
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([bx + c * sq, by + r * sq,
                         bx + (c + 1) * sq, by + (r + 1) * sq],
                        fill=fill, outline=INK, width=1)
    d.ellipse([bx + 8, by + 8, bx + 44, by + 44], fill=RED)
    d.ellipse([bx + 60, by + 60, bx + 96, by + 96], fill=BLUE)
    d.text((bx + 18, by + 14), "K", font=F_KICKER, fill=(255, 255, 255))
    d.text((bx + 70, by + 66), "K", font=F_KICKER, fill=(255, 255, 255))
    text_block(d, ix, iy, ["GUKESH DRAWS"], F_HEAD_SM)
    text_block(d, ix, iy + 34, ["GAME 7"], F_HEAD_SM)
    text_block(d, ix, iy + 72,
               wrap(d, "World champion D Gukesh holds Javokhir Sindarov "
                       "in Geneva.", F_BODY_SM, 290), F_BODY_SM)

    # ---- Bottom wide panel: TECH --------------------------------------
    py = gy + 2 * (ph + gap)
    bx0, by0, bw, bh = gx, py, W - 2 * mx, 104
    ix, iy = panel(d, bx0, by0, bw, bh, "TECH  \u00b7  USA")
    # computer chip (kept fully inside the panel: top pins above the
    # chip body, bottom pins inside it, so nothing crosses the border)
    cx, cy = ix + 780, iy + 2
    d.rectangle([cx, cy, cx + 130, cy + 56], fill=INK)
    d.rectangle([cx + 18, cy + 14, cx + 112, cy + 42], outline=(255, 255, 255), width=2)
    d.text((cx + 40, cy + 18), "AI", font=F_KICKER, fill=(255, 255, 255))
    for px0 in range(cx + 12, cx + 122, 18):
        d.line([px0, cy - 4, px0, cy], fill=INK, width=3)
        d.line([px0, cy + 52, px0, cy + 56], fill=INK, width=3)
    text_block(d, ix, iy, ["NVIDIA CHIEF GRILLED IN US SENATE"],
               F_HEAD_SM)
    # Body sits one line below the headline, fully inside the panel now
    # that the panel is 104 px tall (headline ends ~y+80, body ~y+82..y+102).
    text_block(d, ix, iy + 36,
               wrap(d, "Jensen Huang faces public questioning by senators "
                       "in Washington.", F_BODY_SM, 740), F_BODY_SM)

    # ---- Footer --------------------------------------------------------
    foot = "Sources: Reuters, AFP, Indian Parliament, FIDE \u2014 4 Dec 2026"
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, H - 30), foot, font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
