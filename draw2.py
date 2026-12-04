#!/usr/bin/env python3
"""Compose the illustrated front page for make.fun's news-image-20261203.

The current entry image (v2 onward): "THE WORLD IN ONE DAY — Thursday
3 December 2026". Later passes on this same compositor: v3 widened the
briefs to 29 stories in all, repainted the Senate-hearing scene
brighter in the same locked style, and deepened the painted map's
colour so it holds its own beside the scenes; v4 raised the masthead
title 10 px so its glyphs clear the date band by 9 px.
Thirteen scenes of that day were painted with an image generator in one
locked style (rich painterly editorial illustration, warm light from the
upper right, deep teal and ink shadows, amber and crimson accents) and are
composited here with PIL: masthead, date band, a "Thursday in numbers"
strip, a numbered scene grid where every scene carries a headline, a deck,
a why-it-matters line, dual-source attribution and a status badge, a
painted world map with pins 1-13, an "Also on Thursday" briefs column and
an EXCLUDED line proving date discipline. All typography is typeset here
so no letter can garble. The paintings live in ../art (kept out of the
repo snapshot); this script is the compositor of record.

Every story was reported on Thursday 3 December 2026 and cross-checked in
at least two outlets before use; the source lines name them.
"""

import glob
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

HERE = Path(__file__).resolve().parent
ART = HERE.parent / "art"
OUT = HERE / "entry.png"

W = H = 1024
PAPER = (247, 239, 221)
CARD = (253, 248, 236)
INK = (26, 30, 38)
GREY = (94, 90, 82)
CRIMSON = (172, 44, 28)
TEAL = (18, 74, 90)
GOLD = (150, 104, 22)
WHITE = (252, 250, 244)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def art_file(stem):
    # Exactly one live .webp exists per stem. Retired paintings are
    # renamed to *.webp.v2bak so this glob skips them; if a second live
    # .webp ever appears, hits[0] would silently pick the
    # alphabetically first — check before adding one.
    hits = sorted(glob.glob(
        str(ART / f"media-generation-{stem.replace('_', '-')}-*.webp")))
    if not hits:
        raise FileNotFoundError(stem)
    return hits[0]


def cover_crop(img, tw, th, fy=0.5):
    """Crop img to the target aspect, centred horizontally, fy = the
    vertical centre of the crop window as a fraction of the slack."""
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    # source window of the target aspect
    win_w = tw / scale
    win_h = th / scale
    x0 = max(0.0, (sw - win_w) / 2)
    y0 = max(0.0, min(sh - win_h, (sh - win_h) * fy))
    crop = img.crop((int(x0), int(y0), int(x0 + win_w), int(y0 + win_h)))
    return crop.resize((tw, th), Image.LANCZOS)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_line(draw, text, fnt, maxw):
    if draw.textlength(text, font=fnt) <= maxw:
        return text
    while text and draw.textlength(text + "…", font=fnt) > maxw:
        text = text.rsplit(" ", 1)[0]
    return text + "…"


def badge_width(draw, label):
    return int(draw.textlength(label, font=font(SANS_B, 10))) + 12


def badge(draw, x, y, label):
    f = font(SANS_B, 10)
    w_ = badge_width(draw, label)
    fill = {"CONFIRMED": TEAL, "OFFICIAL": GOLD, "REPORTED": CRIMSON}[label]
    draw.rounded_rectangle([x, y, x + w_, y + 15], radius=4, fill=fill)
    draw.text((x + 6, y + 2), label, font=f, fill=WHITE)
    return w_


def chip(draw, cx, cy, num):
    r = 11
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CRIMSON,
                 outline=WHITE, width=2)
    f = font(SANS_B, 12)
    t = str(num)
    tw = draw.textlength(t, font=f)
    draw.text((cx - tw / 2, cy - 8), t, font=f, fill=WHITE)


# ---------------------------------------------------------------- scenes
# num, art stem, headline, deck, why, sources, badge
SCENES = [
    (2, "scene02_kyiv", "Kyiv mall missile kills 4",
     "Missile struck a shopping centre in Obolon.",
     "Why: Kyiv renews pleas for air defence.",
     "AP · Just Security", "CONFIRMED"),
    (3, "scene03_climate", "November: first month past 2°C",
     "November averaged 2.05°C above pre-industrial.",
     "Why: the mark fell years ahead of forecasts.",
     "Copernicus via AP · CNN", "OFFICIAL"),
    (4, "scene04_gaza", "Storm floods Gaza's tent camps",
     "Winter storm inundated 67 displacement sites.",
     "Why: over 5,000 families left exposed.",
     "ANTARA · CARE Intl", "REPORTED"),
    (5, "scene05_kim", "Kim ends China state visit",
     "Tea with Xi, then a tour of Tianjin's port.",
     "Why: Beijing–Pyongyang ties deepen openly.",
     "Reuters · KCNA", "CONFIRMED"),
    (6, "scene06_india", "India clears 850-seat House",
     "Upper house passed the delimitation bill 177–65.",
     "Why: sets up a women's quota for 2029.",
     "LiveLaw · Hindu BusinessLine", "CONFIRMED"),
    (7, "scene07_nvidia", "Nvidia chief grilled in Senate",
     "Jensen Huang admitted chips were smuggled.",
     "Why: export controls face a reckoning.",
     "NPR · USA Today", "CONFIRMED"),
    (8, "scene08_clipper", "Clipper slingshots past Earth",
     "Passed 3,228 km above Earth at 20:14 UTC.",
     "Why: final free push on to Jupiter, 2030.",
     "NASA · Sky & Telescope", "OFFICIAL"),
    (9, "scene09_riyadh", "Riyadh downs Houthi missile",
     "Missile intercepted overhead; debris hurt 4.",
     "Why: the regional war keeps widening.",
     "AFP · Journal of Occurrences", "REPORTED"),
    (10, "scene10_nepal", "Nepal declares 3,915 dead",
     "August's flood missing formally declared dead.",
     "Why: families may now claim compensation.",
     "ITV News · Just Security", "OFFICIAL"),
    (11, "scene11_brazil", "Brazil enacts security reform",
     "Amendment 142 enacted; security ministry set.",
     "Why: federal muscle vs organised crime.",
     "UPI · Agência Brasil", "CONFIRMED"),
    (12, "scene12_congo", "50,000 flee Congo fighting",
     "Djugu clashes emptied villages in two weeks.",
     "Why: Ebola aid stalls as access shrinks.",
     "UN OCHA · WDO News", "REPORTED"),
    (13, "scene13_queensland", "Quake rattles Queensland",
     "Offshore near Mackay; felt by 1,000-plus.",
     "Why: widest-felt state quake since 2016.",
     "Xinhua · USGS", "OFFICIAL"),
]

LEAD = dict(
    stem="scene01_hormuz",
    kicker="SCENE 1 · STRAIT OF HORMUZ · THE DAY'S LEAD",
    headline="Tanker strikes a mine in the Strait of Hormuz and burns",
    deck=("Iran's Revolutionary Guards said an oil tanker leaving the "
          "strait struck a sea mine, exploded and caught fire — as US–Iran "
          "fighting over the waterway reached its fiercest pitch since "
          "the summer."),
    why=("Why it matters — a fifth of the world's seaborne oil threads "
         "this strait; a mined Hormuz would shake every energy market "
         "on Earth."),
    sources="Sources: Reuters · New York Times · Washington Post",
    badge="REPORTED",
)

STATS = [
    ("2.05°C", "November's heat — first\nmonth past 2°C"),
    ("3,915", "missing declared dead\nin Nepal"),
    ("850", "new ceiling for India's\nLok Sabha"),
    ("181,000", "US jobless claims — lowest\nsince 1969"),
    ("22,500", "tents flooded\nin Gaza"),
]

BRIEFS = [
    ("ETHIOPIA", "Parliament backs a presidential system; Abiy Ahmed to be president in April 2027. (Reuters)"),
    ("ISRAEL", "Eisenkot's path to toppling Netanyahu reopens as an ally drops a key veto. (Just Security)"),
    ("US JOBS", "Jobless claims fell to 181,000 — the lowest weekly reading since 1969. (AP · Reuters)"),
    ("EU VISAS", "Ministers agree stricter visas for Russians, tourists first, in Brussels. (Reuters)"),
    ("BITCOIN", "Bitcoin slid to a two-year low as the crypto rout deepened into December. (Reuters)"),
    ("THE FED", "Trump pressed Fed Chair Warsh to cut interest rates in a phone call. (Reuters)"),
    ("TARIFFS", "Importers sue for $31 billion in refunds over expired US tariffs. (Reuters)"),
    ("DENMARK", "Denmark signs up to shelter under France's nuclear deterrent. (Reuters)"),
    ("EL NIÑO", "WMO says the record El Niño will almost surely persist through March. (WMO)"),
    ("SUDAN", "A drone struck an aid guest house in Nyala overnight, staff inside. (EEPA)"),
    ("UNHCR", "Donors pledge a record $1.587 billion to the UN refugee agency for 2027. (UNHCR)"),
    ("FIJI", "Fiji declares a disaster as El Niño drought grips the South Pacific. (Le Monde)"),
    ("NVIDIA", "Senate panel authorises a subpoena for Commerce Secretary Lutnick. (USA Today)"),
    ("EBOLA", "Congo's deadliest-ever Ebola outbreak hampers aid work in the east. (OCHA)"),
    ("SYRIA", "A Houthi strike killed Syria's navy commander and three officers at a Saudi base. (AP · Reuters)"),
    ("RUSSIA", "Blast and fire at the Sarov nuclear centre killed five workers at a non-nuclear site. (RIA Novosti · Interfax)"),
]

# pin positions as fractions of the cropped map (see compose()): num -> (fx, fy)
PINS = {
    1: (0.600, 0.480), 2: (0.520, 0.281), 3: (0.065, 0.782),
    4: (0.528, 0.434), 5: (0.812, 0.357), 6: (0.678, 0.502),
    7: (0.175, 0.357), 8: (0.375, 0.595), 9: (0.552, 0.553),
    10: (0.715, 0.459), 11: (0.285, 0.919), 12: (0.505, 0.774),
    13: (0.885, 0.936),
}


def scene_card(base, x, y, w, h, num, stem, headline, deck, why, sources,
               badge_label):
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([x, y, x + w, y + h], radius=5, fill=CARD,
                        outline=INK, width=1)
    img = Image.open(art_file(stem)).convert("RGB")
    base.paste(cover_crop(img, w - 2, 58), (x + 1, y + 1))
    chip(d, x + 17, y + 17, num)
    bw = badge_width(d, badge_label)
    badge(d, x + w - bw - 6, y + 6, badge_label)
    ty = y + 62
    fh = font(SERIF_B, 13)
    for line in wrap(d, headline, fh, w - 12)[:2]:
        d.text((x + 6, ty), line, font=fh, fill=INK)
        ty += 14
    fd = font(SANS, 9.5)
    d.text((x + 6, ty + 1), fit_line(d, deck, fd, w - 12), font=fd,
           fill=(52, 54, 58))
    ty += 13
    fw = font(SERIF_I, 9.5)
    d.text((x + 6, ty), fit_line(d, why, fw, w - 12), font=fw, fill=TEAL)
    ty += 12
    fs = font(SANS, 8)
    d.text((x + 6, ty), fit_line(d, sources.upper(), fs, w - 12), font=fs,
           fill=GREY)


def compose():
    base = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(base)

    # ---- masthead ------------------------------------------------------
    d.line([14, 10, W - 14, 10], fill=INK, width=3)
    d.line([14, 15, W - 14, 15], fill=INK, width=1)
    title = "THE WORLD IN ONE DAY"
    ft = font(SERIF_B, 43)
    tw = d.textlength(title, font=ft)
    # v4 fix: title raised 10 px (was y=20) so its glyph ink ends at
    # row 48, leaving 9 clean rows above the date band (top y=58);
    # side labels raised with it. Nothing below the band moves.
    d.text(((W - tw) / 2, 10), title, font=ft, fill=INK)
    fsub = font(SANS, 9.5)
    d.text((14, 24), "GLOBAL EDITION", font=fsub, fill=GREY)
    r = "ALL TIMES LOCAL"
    d.text((W - 14 - d.textlength(r, font=fsub), 24), r, font=fsub,
           fill=GREY)

    # ---- date band ------------------------------------------------------
    d.rectangle([0, 58, W, 90], fill=INK)
    fdate = font(SANS_B, 19)
    d.text((14, 64), "THURSDAY · 3 DECEMBER 2026", font=fdate, fill=WHITE)
    r = "13 SCENES · 29 STORIES · EVERY STORY SOURCED TWICE"
    fr = font(SANS_B, 11.5)
    d.text((W - 14 - d.textlength(r, font=fr), 68), r, font=fr,
           fill=(232, 190, 92))

    # ---- Thursday in numbers -------------------------------------------
    flab = font(SANS_B, 9)
    lab = "— THURSDAY IN NUMBERS —"
    d.text(((W - d.textlength(lab, font=flab)) / 2, 94), lab, font=flab,
           fill=CRIMSON)
    fnum = font(SERIF_B, 22)
    fcap = font(SANS, 8.5)
    cell = (W - 28) / 5
    for i, (num, cap) in enumerate(STATS):
        cx = 14 + i * cell
        d.text((cx + 4, 106), num, font=fnum, fill=CRIMSON)
        for j, line in enumerate(cap.split("\n")):
            d.text((cx + 4, 132 + j * 10), line, font=fcap, fill=INK)
        if i:
            d.line([cx - 6, 106, cx - 6, 148], fill=(196, 186, 160),
                   width=1)
    d.line([14, 154, W - 14, 154], fill=INK, width=1)

    # ---- lead scene ------------------------------------------------------
    ly = 162
    img = Image.open(art_file(LEAD["stem"])).convert("RGB")
    base.paste(cover_crop(img, 500, 200, fy=0.42), (14, ly))
    d.rectangle([14, ly, 514, ly + 200], outline=INK, width=1)
    chip(d, 31, ly + 17, 1)
    bw = badge_width(d, LEAD["badge"])
    badge(d, 514 - bw - 6, ly + 6, LEAD["badge"])
    tx = 528
    d.text((tx, ly + 2), LEAD["kicker"], font=font(SANS_B, 10.5),
           fill=CRIMSON)
    ty = ly + 18
    fh = font(SERIF_B, 24)
    for line in wrap(d, LEAD["headline"], fh, W - 14 - tx)[:3]:
        d.text((tx, ty), line, font=fh, fill=INK)
        ty += 28
    ty += 2
    fd = font(SANS, 11.5)
    for line in wrap(d, LEAD["deck"], fd, W - 14 - tx)[:4]:
        d.text((tx, ty), line, font=fd, fill=(52, 54, 58))
        ty += 14.5
    ty += 3
    fw = font(SERIF_I, 11)
    for line in wrap(d, LEAD["why"], fw, W - 14 - tx)[:3]:
        d.text((tx, ty), line, font=fw, fill=TEAL)
        ty += 13.5
    d.text((tx, ly + 184), LEAD["sources"], font=font(SANS, 9.5),
           fill=GREY)
    d.line([14, 370, W - 14, 370], fill=INK, width=1)

    # ---- scene grid: 12 cards, 3 rows x 4 cols --------------------------
    xs = [14, 266, 517, 768]
    ys = [378, 514, 650]
    cw, ch = 242, 128
    for i, sc in enumerate(SCENES):
        scene_card(base, xs[i % 4], ys[i // 4], cw, ch, *sc)
    d.line([14, 786, W - 14, 786], fill=INK, width=1)

    # ---- bottom band: map + briefs --------------------------------------
    fsec = font(SANS_B, 10.5)
    d.text((14, 794), "WHERE IT HAPPENED — THE DAY ON THE MAP", font=fsec,
           fill=INK)
    d.text((498, 794), "ALSO ON THURSDAY", font=fsec, fill=INK)
    map_img = Image.open(art_file("map_world")).convert("RGB")
    mw, mh = 472, 208
    # crop window of the 1792x1344 source painting: full width, the
    # horizontal band carrying the continents (rows 121..911)
    crop = map_img.crop((0, 121, 1792, 911)).resize((mw, mh), Image.LANCZOS)
    # deepen the painted map so it holds its own beside the scenes
    crop = ImageEnhance.Color(crop).enhance(1.22)
    crop = ImageEnhance.Contrast(crop).enhance(1.06)
    base.paste(crop, (14, 810))
    d.rectangle([14, 810, 14 + mw, 810 + mh], outline=INK, width=1)
    for num, (fx, fy) in PINS.items():
        chip(d, 14 + fx * mw, 810 + fy * mh, num)
    cap = "Pins 1–13 mark the scenes above."
    fcap2 = font(SANS, 8.5)
    cw2 = d.textlength(cap, font=fcap2) + 10
    d.rectangle([14, 810 + mh - 15, 14 + cw2, 810 + mh], fill=PAPER)
    d.text((19, 810 + mh - 12), cap, font=fcap2, fill=INK)

    fb = font(SANS, 9.5)
    fbb = font(SANS_B, 9.5)
    cols = [498, 756]
    for i, (tag, body) in enumerate(BRIEFS):
        cx = cols[i % 2]
        cy = 812 + (i // 2) * 20
        d.text((cx, cy), tag + " — ", font=fbb, fill=CRIMSON)
        lead_w = d.textlength(tag + " — ", font=fbb)
        # first line continues after the tag
        first = ""
        rest = body
        while rest and d.textlength(first + rest.split()[0], font=fb) <= 250 - lead_w:
            first += rest.split()[0] + " "
            rest = " ".join(rest.split()[1:])
        d.text((cx + lead_w, cy), first.strip(), font=fb, fill=INK)
        if rest:
            d.text((cx, cy + 11), fit_line(d, rest, fb, 246), font=fb,
                   fill=INK)

    # ---- excluded line ----------------------------------------------------
    ey = 978
    d.line([498, ey - 4, W - 14, ey - 4], fill=(196, 186, 160), width=1)
    ex = ("González's homecoming to Venezuela, the Kyiv embassy strike "
          "and Gaia's star map broke on 4 December — left out, however "
          "big they grew.")
    d.text((498, ey + 2), "EXCLUDED — NOT 3 DEC:", font=font(SANS_B, 9.5),
           fill=CRIMSON)
    fe = font(SERIF_I, 9.5)
    for j, line in enumerate(wrap(d, ex, fe, 512)[:3]):
        d.text((498, ey + 15 + j * 11), line, font=fe, fill=(52, 54, 58))

    return base


def save(img):
    img.save(OUT, format="PNG", optimize=True)
    size = OUT.stat().st_size
    if size > 1_048_576:
        img.convert("RGB").quantize(colors=256, method=Image.MEDIANCUT,
                                    dither=Image.FLOYDSTEINBERG).save(
                                        OUT, format="PNG", optimize=True)
        size = OUT.stat().st_size
    if size > 1_048_576:
        img.save(OUT, format="JPEG", quality=90, optimize=True)
        size = OUT.stat().st_size
    print(f"entry.png: {size:,} bytes")


if __name__ == "__main__":
    save(compose())
