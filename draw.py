#!/usr/bin/env python3
"""Draw the entry image for make.fun's news-image-20261203 contest.

A one-page newspaper front page summing up the world news of Thursday
3 December 2026, drawn in flat vector style with PIL so the text stays
crisp: masthead, a bold date band, a wide lead story (the Strait of
Hormuz), four story panels (Kyiv, Israel, Riyadh, Nepal), an ALSO TODAY
line (Ethiopia) and a closing ticker. Output: entry.png, 1024x1024.

NOTE — this is the v1 generator, kept for provenance only. The current
entry image is composed by draw2.py. Do NOT run this script in the
repo directory: it saves to a CWD-relative "entry.png" and would
overwrite the shipped entry image with this flat v1 page.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
PAPER = (248, 244, 233)
INK = (18, 28, 38)
RED = (178, 34, 44)
GREY = (92, 100, 108)
CAPTION = (40, 48, 56)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, fnt, width):
    """Greedy word wrap: the lines of `text` that fit `width` in `fnt`."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(d, x, y, text, fnt, fill, width, leading=1.2):
    """Draw wrapped text at (x, y); return the y just below it."""
    for line in wrap_text(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def fitted(d, text, path, size, max_width):
    """The largest font at or below `size` that keeps `text` in `max_width`."""
    while size > 10 and d.textlength(text, font=font(path, size)) > max_width:
        size -= 2
    return font(path, size)


def centred(d, y, text, fnt, fill):
    d.text(((PAGE - d.textlength(text, font=fnt)) / 2, y), text,
           font=fnt, fill=fill)


# ------------------------------------------------------------- scenes

def paint_hormuz(d, box):
    """Lead scene: a tanker ablaze in a mined strait at dusk."""
    x0, y0, x1, y1 = box
    sky = [(255, 190, 110), (250, 150, 100), (214, 110, 105), (140, 90, 120)]
    band_h = (y1 - y0) // (len(sky) + 2)
    for i, colour in enumerate(sky):
        d.rectangle([x0, y0 + i * band_h, x1, y0 + (i + 1) * band_h + 2],
                    fill=colour)
    sea_y = y0 + 4 * band_h
    d.rectangle([x0, sea_y, x1, y1], fill=(24, 62, 96))
    for i in range(5):  # wave glints on the water
        wy = sea_y + 14 + i * 16
        d.line([x0 + 18 + (i % 3) * 30, wy, x0 + 74 + (i % 3) * 30, wy],
               fill=(90, 140, 180), width=3)
    d.ellipse([x0 + 36, y0 + 26, x0 + 96, y0 + 86], fill=(255, 240, 180))
    # tanker hull, superstructure and funnel, sitting low on the water
    hx0, hy = x0 + 66, sea_y + 26
    d.polygon([(hx0, hy), (hx0 + 236, hy), (hx0 + 214, hy + 26),
               (hx0 + 24, hy + 26)], fill=INK)
    d.rectangle([hx0 + 26, hy - 16, hx0 + 70, hy], fill=INK)
    d.rectangle([hx0 + 168, hy - 30, hx0 + 196, hy], fill=INK)
    d.rectangle([hx0 + 176, hy - 40, hx0 + 188, hy - 30], fill=INK)
    d.line([hx0 + 8, hy + 8, hx0 + 230, hy + 8], fill=(200, 60, 50), width=4)
    # flames and a smoke column over the stern
    fx, fy = hx0 + 196, hy - 40
    d.polygon([(fx - 16, fy), (fx + 2, fy - 34), (fx + 20, fy)], fill=(255, 122, 26))
    d.polygon([(fx - 8, fy), (fx + 3, fy - 20), (fx + 13, fy)], fill=(255, 196, 64))
    for sx, sy, sr in [(fx + 8, fy - 52, 13), (fx + 22, fy - 72, 18),
                       (fx + 40, fy - 94, 24)]:
        d.ellipse([sx - sr, sy - sr + 10, sx + sr, sy + sr + 10],
                  fill=(105, 100, 100))
    # a spiked naval mine bobbing in the foreground water
    mx, my = x0 + 288, sea_y + 62
    d.ellipse([mx - 17, my - 17, mx + 17, my + 17], fill=(30, 34, 40))
    for dx, dy in [(-22, -8), (22, -8), (-14, -20), (14, -20), (0, -26),
                   (-24, 10), (24, 10)]:
        d.line([mx, my, mx + dx, my + dy], fill=(30, 34, 40), width=5)
        d.ellipse([mx + dx - 4, my + dy - 4, mx + dx + 4, my + dy + 4],
                  fill=(30, 34, 40))
    d.ellipse([mx - 6, my - 8, mx + 2, my], fill=(210, 60, 50))


def paint_kyiv(d, box):
    """A shopping centre with a shattered corner under a night sky."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(34, 52, 86))
    bx0, by0, bx1, by1 = x0 + 16, y0 + 58, x0 + 96, y1 - 18
    d.rectangle([bx0, by0, bx1, by1], fill=(216, 208, 192))
    d.rectangle([bx0 - 4, by0 - 9, bx1 + 4, by0], fill=INK)
    for r in range(3):
        for c in range(2):
            wx, wy = bx0 + 11 + c * 34, by0 + 13 + r * 31
            d.rectangle([wx, wy, wx + 21, wy + 17], fill=(96, 116, 138))
    # the strike-torn corner and its smoke
    d.polygon([(bx1 - 26, by0), (bx1, by0), (bx1, by0 + 30), (bx1 - 12, by0 + 18),
               (bx1 - 21, by0 + 34)], fill=(58, 53, 48))
    for sx, sy, sr in [(bx1 - 2, by0 - 13, 9), (bx1 + 9, by0 - 27, 13),
                       (bx1 + 21, by0 - 43, 16)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(148, 148, 148))
    # incoming missile: a bright streak with a warhead tip
    d.line([x0 + 150, y0 + 8, x0 + 108, y0 + 52], fill=(255, 209, 102), width=5)
    d.polygon([(x0 + 108, y0 + 52), (x0 + 118, y0 + 40), (x0 + 122, y0 + 54)],
              fill=(255, 240, 200))
    # interceptor arcs rising to meet it
    d.arc([x0 + 40, y0 + 66, x0 + 152, y0 + 190], start=205, end=325,
          fill=(140, 200, 255), width=3)
    d.rectangle([x0, y1 - 12, x1, y1 - 6], fill=(0, 91, 187))
    d.rectangle([x0, y1 - 6, x1, y1], fill=(255, 213, 0))


def paint_israel(d, box):
    """A parliament portico and a ballot going into its box."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(196, 216, 232))
    # portico: entablature on four columns
    px0, py0, px1 = x0 + 14, y0 + 30, x0 + 92
    d.rectangle([px0 - 4, py0, px1 + 4, py0 + 10], fill=(240, 238, 230))
    d.polygon([(px0 - 4, py0), (px1 + 4, py0), ((px0 + px1) // 2, py0 - 16)],
              fill=(240, 238, 230))
    for i in range(4):
        cx = px0 + 6 + i * 22
        d.rectangle([cx, py0 + 10, cx + 9, y1 - 34], fill=(240, 238, 230))
    d.rectangle([px0 - 4, y1 - 34, px1 + 4, y1 - 26], fill=(240, 238, 230))
    # ballot box in front, ballot sliding in with a bold tick
    bx0, by0, bx1, by1 = x0 + 104, y0 + 74, x0 + 150, y1 - 26
    d.rectangle([bx0, by0, bx1, by1], fill=(240, 238, 230))
    d.rectangle([bx0 + 8, by0 - 4, bx1 - 8, by0], fill=INK)
    d.polygon([(bx0 + 13, by0 - 34), (bx1 - 13, by0 - 28), (bx1 - 17, by0 - 2),
               (bx0 + 17, by0 - 8)], fill=(255, 255, 255))
    d.line([bx0 + 20, by0 - 22, bx0 + 26, by0 - 15], fill=(0, 56, 147), width=4)
    d.line([bx0 + 26, by0 - 15, bx1 - 19, by0 - 27], fill=(0, 56, 147), width=4)
    d.rectangle([x0, y1 - 12, x1, y1 - 6], fill=(255, 255, 255))
    d.rectangle([x0, y1 - 6, x1, y1], fill=(0, 56, 147))


def paint_riyadh(d, box):
    """Skyline at dusk, an incoming missile and the burst that stops it."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(70, 52, 92))
    # skyline silhouettes with lit windows
    towers = [(8, 62, 30), (42, 44, 24), (70, 78, 34), (108, 52, 26),
              (136, 68, 20)]
    for tx, th, tw_ in towers:
        d.rectangle([x0 + tx, y1 - 18 - th, x0 + tx + tw_, y1 - 18], fill=INK)
        for wy in range(y1 - 18 - th + 8, y1 - 28, 12):
            d.rectangle([x0 + tx + 5, wy, x0 + tx + 10, wy + 5],
                        fill=(255, 209, 102))
    # missile trail diving in, interceptor streak rising, burst between
    d.line([x0 + 146, y0 + 10, x0 + 88, y0 + 62], fill=(255, 150, 90), width=4)
    d.line([x0 + 30, y1 - 22, x0 + 82, y0 + 70], fill=(170, 220, 255), width=3)
    cx, cy = x0 + 85, y0 + 66
    for ang in range(0, 360, 45):
        import math
        ex = cx + int(17 * math.cos(math.radians(ang)))
        ey = cy + int(17 * math.sin(math.radians(ang)))
        d.line([cx, cy, ex, ey], fill=(255, 226, 130), width=4)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 240, 200))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(0, 108, 53))


def paint_nepal(d, box):
    """Himalayan peaks above a flooded valley village."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(168, 200, 226))
    peaks = [(x0 - 6, 96, 52), (x0 + 38, 74, 74), (x0 + 88, 88, 60),
             (x0 + 124, 70, 80)]
    for px, pw, ph in peaks:
        top = y1 - 18 - ph
        d.polygon([(px, y1 - 18), (px + pw // 2, top), (px + pw, y1 - 18)],
                  fill=(110, 128, 148))
        d.polygon([(px + pw // 2 - 11, top + 20), (px + pw // 2, top),
                   (px + pw // 2 + 11, top + 20), (px + pw // 2 + 4, top + 13),
                   (px + pw // 2, top + 19), (px + pw // 2 - 5, top + 12)],
                  fill=(255, 255, 255))
    # floodwater across the valley floor, rooftops poking out
    d.rectangle([x0, y1 - 34, x1, y1], fill=(52, 96, 138))
    for hx, hw in [(18, 30), (66, 24), (112, 32)]:
        d.rectangle([x0 + hx, y1 - 44, x0 + hx + hw, y1 - 30], fill=(150, 96, 64))
        d.polygon([(x0 + hx - 3, y1 - 44), (x0 + hx + hw // 2, y1 - 56),
                   (x0 + hx + hw + 3, y1 - 44)], fill=(90, 52, 40))
    for i in range(4):
        wy = y1 - 24 + i * 5
        d.line([x0 + 10 + i * 8, wy, x0 + 44 + i * 8, wy],
               fill=(120, 168, 205), width=2)


def paint_ethiopia(d, box):
    """A small parliament portico over a green-gold-red ribbon."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(30, 44, 66))
    px0, py0, px1 = x0 + 22, y0 + 14, x1 - 22
    d.rectangle([px0 - 3, py0, px1 + 3, py0 + 7], fill=(238, 236, 228))
    for i in range(4):
        cx = px0 + 5 + i * 21
        d.rectangle([cx, py0 + 7, cx + 7, y1 - 16], fill=(238, 236, 228))
    d.rectangle([px0 - 3, y1 - 16, px1 + 3, y1 - 11], fill=(238, 236, 228))
    third = (x1 - x0) // 3
    for i, colour in enumerate([(7, 137, 48), (252, 209, 22), (218, 18, 26)]):
        d.rectangle([x0 + i * third, y1 - 8, x0 + (i + 1) * third + 1, y1],
                    fill=colour)


# ------------------------------------------------------------- layout

MX = 46
RIGHT = PAGE - MX
CHIP = 160


def story_panel(d, box, scene, kicker, headline, caption):
    x0, y0, x1, y1 = box
    scene(d, (x0, y0, x0 + CHIP, y1))
    tx = x0 + CHIP + 16
    d.text((tx, y0 + 1), kicker, font=font(SANS_B, 18), fill=RED)
    y = block(d, tx, y0 + 24, headline, font(SERIF_B, 28), INK,
              x1 - tx, leading=1.07)
    block(d, tx, y + 5, caption, font(SANS, 19), CAPTION, x1 - tx,
          leading=1.15)


def main():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)

    # double-ruled page frame
    d.rectangle([16, 16, PAGE - 16, PAGE - 16], outline=INK, width=3)
    d.rectangle([24, 24, PAGE - 24, PAGE - 24], outline=INK, width=1)

    # masthead
    masthead = fitted(d, "THE WORLD TODAY", SERIF_B, 92, RIGHT - MX)
    centred(d, 30, "THE WORLD TODAY", masthead, INK)
    d.line([MX, 122, RIGHT, 122], fill=INK, width=3)
    d.line([MX, 128, RIGHT, 128], fill=INK, width=1)

    # date band — the day, named in full
    d.rectangle([MX, 140, RIGHT, 196], fill=INK)
    date_font = fitted(d, "THURSDAY · 3 DECEMBER 2026", SANS_B, 41, RIGHT - MX - 20)
    centred(d, 147, "THURSDAY · 3 DECEMBER 2026", date_font, (255, 255, 255))
    centred(d, 204, "ONE PICTURE · THE WHOLE DAY'S WORLD NEWS",
            font(SANS_B, 19), GREY)

    # ---- lead story: the Strait of Hormuz
    ly0, ly1 = 234, 476
    paint_hormuz(d, (MX, ly0, MX + 360, ly1))
    tx = MX + 384
    d.text((tx, ly0 + 2), "STRAIT OF HORMUZ — THE TOP STORY",
           font=font(SANS_B, 18), fill=RED)
    y = block(d, tx, ly0 + 27, "TANKER HITS A MINE", font(SERIF_B, 48), INK,
              RIGHT - tx, leading=1.06)
    block(d, tx, y + 7,
          "Iran's Revolutionary Guards say a tanker leaving the strait "
          "hit a sea mine and caught fire, as US and Iranian forces "
          "clash over the waterway at their fiercest since summer.",
          font(SANS, 22), CAPTION, RIGHT - tx, leading=1.24)
    d.line([MX, ly1 + 14, RIGHT, ly1 + 14], fill=INK, width=2)

    # ---- four story panels, two by two
    gy0 = ly1 + 28
    row_h, gap = 168, 12
    col_w = (RIGHT - MX - gap) // 2
    stories = [
        (paint_kyiv, "UKRAINE · KYIV", "MALL STRUCK IN KYIV",
         "A Russian ballistic missile hits an Obolon mall — at least "
         "four killed, 26 wounded."),
        (paint_israel, "ISRAEL · POLITICS", "EISENKOT NEARS POWER",
         "His bid to oust Netanyahu is back on track as allies accept "
         "an Arab-backed coalition."),
        (paint_riyadh, "SAUDI ARABIA · RIYADH", "HOUTHI MISSILE DOWNED",
         "Saudi defences intercept it; debris injures four. A second "
         "strike kills four Syrian officers."),
        (paint_nepal, "NEPAL · DISASTER", "MISSING DECLARED DEAD",
         "Nepal declares its 3,915 flood-missing dead, so families "
         "can claim compensation."),
    ]
    for i, (scene, kick, head, cap) in enumerate(stories):
        r, c = divmod(i, 2)
        bx = MX + c * (col_w + gap)
        by = gy0 + r * (row_h + gap)
        story_panel(d, (bx, by, bx + col_w, by + row_h), scene, kick, head, cap)
    gy1 = gy0 + 2 * row_h + gap

    # ---- also today: Ethiopia
    ay0 = gy1 + 10
    d.line([MX, ay0, RIGHT, ay0], fill=INK, width=2)
    paint_ethiopia(d, (MX, ay0 + 10, MX + 120, ay0 + 68))
    tx = MX + 138
    d.text((tx, ay0 + 12), "ALSO TODAY · ETHIOPIA", font=font(SANS_B, 18),
           fill=RED)
    block(d, tx, ay0 + 35,
          "Parliament votes to make the country a presidential republic, "
          "clearing Prime Minister Abiy Ahmed to become president in "
          "April 2027.",
          font(SANS, 20), CAPTION, RIGHT - tx, leading=1.22)

    # ---- closing ticker
    ty0 = ay0 + 90
    d.rectangle([MX, ty0, RIGHT, PAGE - 28], fill=INK)
    tick_font = font(SANS_B, 17)
    ticker = ("MARKETS: BITCOIN AT A TWO-YEAR LOW · TRUMP PRESSES THE FED "
              "TO CUT RATES · $31BN TARIFF-REFUND SUIT FILED · DENMARK "
              "JOINS FRANCE'S NUCLEAR DETERRENT")
    ty = ty0 + 5
    for line in wrap_text(d, ticker, tick_font, RIGHT - MX - 28)[:2]:
        centred(d, ty, line, tick_font, (255, 255, 255))
        ty += 20

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
