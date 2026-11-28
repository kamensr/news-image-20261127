#!/usr/bin/env python3
"""Render the news-image-20261127 poster: 49 stories from Friday 27 Nov 2026.

Flat-illustration newspaper style, 1024x1024 PNG. All copy comes from the
research brief (news-image-20261127-brief.md). Drawn from scratch with PIL.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---------- palette ----------
PAPER = (253, 251, 246)
INK = (24, 24, 24)
NAVY = (26, 42, 74)
NAVY_LIGHT = (38, 58, 96)
RED = (178, 34, 34)
GREEN = (27, 120, 70)
GOLD = (196, 145, 20)
TEAL = (20, 110, 96)
GRAY = (102, 102, 102)
LIGHT_GRAY = (216, 213, 204)
RULE = (180, 175, 162)
BLUE_EU = (0, 51, 153)
YELLOW_EU = (255, 204, 0)
SKY = (214, 230, 240)
SAND = (238, 228, 205)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star(d, cx, cy, r, color):
    """Five-point star."""
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


# ---------- data (from the brief) ----------
TIMELINE = [
    ("01:40 UTC", "Brent crude $96.19 at the open (sembr.live)"),
    ("04:00 UTC", "CPTPP Hanoi: accession groups for UAE, Indonesia, Philippines"),
    ("07:00 UTC", "Asia closes higher: CSI 300 +4.2%, KOSPI +4.3%"),
    ("14:00 UTC", "Valencia: Marquez sets lap record 1:28.483"),
    ("16:00 UTC", "EU summit ends: no budget deal, EUR45bn loan backed"),
    ("18:00 UTC", "Wall Street closes: S&P +1.6% to 7,297.49"),
]

FEATURES = [
    {
        "tag": "EUROPE  ·  POLITICS",
        "chip": "CONFIRMED",
        "chip_color": GREEN,
        "head": "EU summit fails on budget — but 24 states back EUR45bn Ukraine loan",
        "body": ("Leaders end the extraordinary summit with no deal on the EUR1.58tn "
                 "2028–2034 budget; they return to it 17–18 Dec. Separately, 24 states "
                 "back a EUR45bn Ukraine loan for 2027 — up to EUR25bn military + EUR20bn "
                 "budget support — covering ~64% of Kyiv's EUR70bn gap. Formal approval pending."),
        "src": "Sources: komersant.ua, polandinsight.com, EU Today, AP",
        "art": "eu",
    },
    {
        "tag": "EUROPE  ·  SPORT",
        "chip": "CONFIRMED",
        "chip_color": GREEN,
        "head": "Marquez announces retirement — then sets a Valencia lap record",
        "body": ("Marc Marquez, 33, says this weekend's Valencia GP will be his last "
                 "MotoGP race, days after sealing an eighth premier-class title. Hours "
                 "later he tops Friday Practice with a new circuit record, 1:28.483 — "
                 "+0.247 ahead of Bezzecchi. Ducati confirms; his contract ran to 2028."),
        "src": "Sources: Cycle News, FINCHANNEL, asiatoday.id",
        "art": "moto",
    },
    {
        "tag": "NORTH AMERICA  ·  MARKETS",
        "chip": "CONFIRMED",
        "chip_color": GREEN,
        "head": "Wall Street's best week in over a year as chips lead the rebound",
        "body": ("Black Friday half-day session: S&P 500 +1.60% to 7,297.49, Nasdaq "
                 "+2.31% to 24,129.50, Dow +1.18% to 50,774.94 (AP figures). For the week "
                 "the S&P rose 5.6% — its best since April 2025 — reversing last week's "
                 "rout. SanDisk +16% as chips surge."),
        "src": "Sources: Reuters via Kitco, AP, Investopedia, MarketWatch",
        "art": "chart",
    },
    {
        "tag": "MIDDLE EAST  ·  ENERGY",
        "chip": "CLAIM",
        "chip_color": RED,
        "head": "Blockade-runner disabled in the Gulf; mine claims unconfirmed",
        "body": ("US CENTCOM disables a commercial vessel breaching the Iranian naval "
                 "blockade in the Gulf of Oman. The IRGC claims two tankers struck mines "
                 "in Hormuz — CLAIM, unconfirmed. The Saudi-led coalition says it hit 50 "
                 "targets in Yemen after Thursday's Aramco strike. Brent nears $98."),
        "src": "Sources: meclive.com SITREP 27 Nov, dubaitweet.com, sembr.live",
        "art": "tanker",
    },
]

MINIS = [
    ("CHINA STIMULUS RALLY",
     "CSI 300 +4.2%, STAR 50 +15% as Beijing pledges a bigger 'national team' role."),
    ("DRONE NIGHT OVER UKRAINE",
     "Russia launches 155 drones; defences down 110; 1 killed in Zaporizhzhia."),
    ("NZ DEADLOCK",
     "Coalition 65/130, one seat short; Opportunity Party (7) is kingmaker."),
    ("CPTPP EXPANDS",
     "Accession groups for UAE, Indonesia, Philippines; Costa Rica declines."),
    ("USAF CLOUD BREACH",
     "Hackers breach Cloud One, the Air Force's flagship cloud platform."),
    ("HEGSETH IMPEACHMENT BLOCKED",
     "House votes to table the resolution, along party lines."),
    ("DEPARDIEU TO STAND TRIAL",
     "Paris court orders trial on a 2018 rape charge."),
    ("TARIFFS PROPOSED",
     "US proposes new tariffs on 14 partners incl. China, Japan, EU."),
    ("QUEBEC SECULARISM LAW UPHELD",
     "Canada's top court largely upholds the religious-symbols ban."),
    ("DARK EAGLE DEPLOYED",
     "US Army fields its first hypersonic weapon battery."),
    ("INDONESIA: CPNS OPENS",
     "Registration opens for 154,052 formations."),
    ("INDONESIA: DSSA",
     "Bareskrim uncovers alleged share manipulation; losses ~Rp16tn."),
]

ONELINERS = [
    "Spain wraps up general-election campaigning as voters head to the polls.",
    "Venezuela considers lifting restrictions on opposition politicians.",
    "UN identifies 16 hunger hotspots where food insecurity is set to worsen.",
    "Taiwan holds local elections Saturday — a test for Lai's DPP vs the KMT.",
    "China issues a five-year plan to expand national defence education to 2030.",
    "Myanmar's president says the government will refuse some ICJ measures.",
    "Trump appears to have softened the wording of a joint NATO statement. [CLAIM]",
    "Erdogan formally approves the Mecca Joint Defence Agreement.",
    "King Charles begins a Caribbean tour centred on the legacy of slavery.",
    "India: Supreme Court rules every PMLA bench must include a judicial member.",
    "Court blow puts Bawag's EUR1.62bn takeover of PTSB in doubt.",
    "India and UAE to fast-track joint development of next-gen defence systems.",
    "Trump calls on Putin to end \"military aggression\" in Europe.",
    "US-made vehicles are 40% of Canadian imports by value in 2026, down from 49.1%.",
    "Black Friday: ~$12.9bn expected to be spent, +9.2% YoY (Adobe Analytics).",
    "Bitcoin slides ~2.7% to near $58,900 in thin morning trade.",
    "Brent crude ~$97.71, on track for its first weekly gain in four weeks.",
    "Karachi: death toll from the Baloch Colony building collapse rises to 7.",
    "INDONESIA: Five ministries consolidated under Kemenko Perekonomian (Perpres 98/2026).",
    "INDONESIA: 92 WNI rescued from a human-trafficking ring in Noida, India.",
    "INDONESIA: Landslide in Susukan, Banjarnegara — 7 missing, 142 evacuated.",
    "INDONESIA: Basarnas closes Pongkor mine search; 14 miners still missing.",
    "INDONESIA: Citarum River floods Dayeuhkolot; 19,798 residents affected.",
    "INDONESIA: BNPB — 437 dead, 21 missing in 2026 disasters (data per 27 Nov).",
    "INDONESIA: Menkomdigi Meutya Hafid reviews digital learning in Bekasi.",
    "Moto2: Senna Agius tops Friday practice in Valencia, 1:31.767.",
    "Moto3: David Almansa leads Friday practice, 1:36.402, Valencia.",
    "INDONESIA: Kemenhub inspects 6,966 buses ahead of Nataru; 851 banned.",
    "INDONESIA: BMKG warns of waves up to 4m in the Arafura Sea, 27–30 Nov.",
    "INDONESIA: Subsidised-housing quota still has 100k+ units left of 350k.",
    "INDONESIA: Kemenhut denies Bezos Earth Fund deal on Javan rhino relocation.",
    "INDONESIA: UGM rector Ova Emilia reported to Bareskrim over Jokowi statement.",
    "INDONESIA: Prabowo — governance \"belum cukup baik, terlalu banyak korupsi\".",
]

# (label, lon, lat, label offset dx, dy)
PINS = [
    ("F1", 4.35, 50.85, 8, -14),
    ("F2", -0.38, 39.47, 8, 6),
    ("F3", -74.0, 40.7, -30, -16),
    ("F4", 56.5, 26.5, 8, -14),
    ("M1", 116.4, 39.9, 8, -14),
    ("M2", 30.5, 50.45, 8, -14),
    ("M3", 174.8, -41.3, -34, -6),
    ("M4", 105.85, 21.0, 8, -18),
    ("M5", -77.0, 38.9, -32, 8),
    ("M9", -71.2, 46.8, 6, -16),
    ("M11", 106.8, -6.2, 8, 8),
]

CONTINENTS = {
    "na": [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
           (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
           (-80, 32), (-81, 26), (-90, 21), (-97, 16), (-94, 17), (-86, 13),
           (-83, 9), (-79, 9), (-92, 15), (-105, 20), (-110, 24), (-114, 29),
           (-120, 34), (-124, 40), (-124, 48), (-130, 55), (-145, 60),
           (-155, 58), (-165, 60)],
    "sa": [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
           (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
           (-70, -54), (-66, -55), (-68, -50), (-62, -42), (-57, -38),
           (-52, -33), (-48, -28), (-40, -22), (-35, -9), (-35, -6),
           (-43, -3), (-50, 0), (-55, 4), (-60, 8), (-68, 11), (-75, 10)],
    "eu": [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
           (10, 59), (5, 60), (12, 61), (18, 56), (21, 55), (24, 59), (28, 60),
           (30, 62), (25, 65), (30, 70), (40, 68), (45, 66), (40, 60),
           (35, 55), (30, 50), (28, 46), (23, 40), (19, 42), (15, 44),
           (12, 44), (8, 44), (3, 43), (-1, 38), (-6, 36)],
    "af": [(-6, 35), (-10, 31), (-17, 15), (-17, 12), (-12, 8), (-8, 5), (0, 6),
           (6, 4), (9, 4), (12, -1), (13, -8), (12, -17), (14, -22), (16, -28),
           (20, -35), (28, -33), (33, -26), (35, -22), (40, -16), (40, -10),
           (46, -1), (51, 2), (51, 11), (48, 11), (43, 12), (40, 15), (38, 18),
           (37, 22), (35, 28), (32, 31), (22, 33), (11, 34), (10, 37)],
    "as": [(30, 62), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
           (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
           (160, 69), (170, 67), (178, 65), (170, 60), (162, 56), (158, 52),
           (150, 59), (142, 50), (140, 45), (135, 43), (130, 42), (127, 40),
           (122, 38), (120, 32), (122, 28), (118, 25), (110, 20), (108, 18),
           (105, 10), (103, 8), (100, 7), (98, 10), (95, 16), (92, 21),
           (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 15),
           (72, 20), (68, 23), (66, 25), (62, 25), (58, 26), (56, 27),
           (52, 28), (50, 29), (48, 30), (44, 29), (40, 30), (38, 32),
           (36, 36), (33, 36), (30, 36), (27, 40), (26, 38), (30, 42),
           (33, 45), (30, 50), (35, 55)],
    "au": [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
           (132, -32), (135, -35), (138, -35), (140, -38), (145, -38),
           (150, -37), (153, -32), (153, -27), (150, -22), (146, -19),
           (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
           (130, -13), (126, -14), (122, -17), (118, -20)],
    "nz": [(167, -45), (170, -42), (173, -41), (175, -38), (177, -38),
           (174, -41), (171, -43), (168, -46)],
}


def draw_illustration(d, kind, x, y, w, h):
    """Flat vector illustration inside box (x, y, w, h)."""
    if kind == "eu":
        d.rectangle([x, y, x + w, y + h], fill=BLUE_EU)
        cx, cy = x + w // 2, y + h // 2 - 6
        for i in range(12):
            ang = -math.pi / 2 + i * math.pi / 6
            star(d, cx + 42 * math.cos(ang), cy + 42 * math.sin(ang), 7, YELLOW_EU)
        d.text((x + w // 2, y + h - 18), "24 BACK THE LOAN",
               font=font(F_SANS_B, 11), fill=(255, 255, 255), anchor="mm")
    elif kind == "moto":
        d.rectangle([x, y, x + w, y + h], fill=(30, 30, 34))
        # checkered flag, top-left
        for r in range(3):
            for c in range(4):
                col = (255, 255, 255) if (r + c) % 2 == 0 else (10, 10, 10)
                d.rectangle([x + 8 + c * 12, y + 8 + r * 12,
                             x + 8 + (c + 1) * 12, y + 8 + (r + 1) * 12], fill=col)
        d.rectangle([x + 8, y + 8, x + 56, y + 44], outline=(255, 255, 255), width=2)
        # speed lines
        for i, yy in enumerate((y + 66, y + 80, y + 94)):
            d.line([x + 14, yy, x + 70 + i * 14, yy], fill=(255, 204, 0), width=4)
        d.text((x + w // 2, y + h - 22), "1:28.483", font=font(F_SANS_B, 22),
               fill=(255, 204, 0), anchor="mm")
        d.text((x + w // 2, y + h - 6), "NEW VALENCIA RECORD",
               font=font(F_SANS_B, 9), fill=(255, 255, 255), anchor="mm")
    elif kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(232, 244, 234))
        base = y + h - 26
        bars = [18, 28, 25, 42, 54, 72]
        bw = 16
        for i, bh in enumerate(bars):
            bx = x + 12 + i * 20
            d.rectangle([bx, base - bh, bx + bw, base], fill=GREEN)
        # trend arrow above the bar tops (title sits at y+12, clear of it)
        d.line([x + 12, y + 52, x + w - 12, y + 30], fill=RED, width=3)
        d.polygon([(x + w - 12, y + 30), (x + w - 26, y + 26),
                   (x + w - 22, y + 38)], fill=RED)
        d.text((x + w // 2, y + 12), "S&P +1.6%", font=font(F_SANS_B, 15),
               fill=NAVY, anchor="mm")
        d.text((x + w // 2, y + h - 10), "BEST WEEK SINCE APR 2025",
               font=font(F_SANS_B, 9), fill=GRAY, anchor="mm")
    elif kind == "tanker":
        d.rectangle([x, y, x + w, y + h], fill=SKY)
        # sun
        d.ellipse([x + w - 40, y + 8, x + w - 12, y + 36], fill=(255, 196, 66))
        # hull
        d.polygon([(x + 12, y + 78), (x + w - 12, y + 78), (x + w - 26, y + 102),
                   (x + 26, y + 102)], fill=(60, 60, 66))
        # containers
        d.rectangle([x + 24, y + 58, x + 52, y + 78], fill=RED)
        d.rectangle([x + 56, y + 62, x + 84, y + 78], fill=GOLD)
        d.rectangle([x + 88, y + 58, x + 112, y + 78], fill=TEAL)
        # funnel + smoke
        d.rectangle([x + 116, y + 52, x + 126, y + 78], fill=(40, 40, 44))
        d.ellipse([x + 112, y + 38, x + 122, y + 48], fill=(200, 200, 200))
        d.ellipse([x + 118, y + 26, x + 130, y + 38], fill=(220, 220, 220))
        # waves
        for yy in (y + 108, y + 118):
            d.arc([x + 6, yy, x + 34, yy + 12], 0, 180, fill=NAVY, width=2)
            d.arc([x + 46, yy, x + 74, yy + 12], 0, 180, fill=NAVY, width=2)
            d.arc([x + 86, yy, x + 114, yy + 12], 0, 180, fill=NAVY, width=2)
        d.text((x + w // 2, y + h - 8), "BRENT ~$98",
               font=font(F_SANS_B, 10), fill=NAVY, anchor="mm")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 10  # side margin

    # ---------- kicker ----------
    d.rectangle([0, 0, W, 26], fill=NAVY)
    d.text((MX, 13), "ONE DAY OF WORLD NEWS, ONE PICTURE",
           font=font(F_SANS_B, 13), fill=(255, 255, 255), anchor="lm")
    d.text((W - MX, 13), "49 STORIES  ·  7 REGIONS  ·  EVERY ONE FROM THIS FRIDAY",
           font=font(F_SANS_B, 12), fill=(255, 204, 0), anchor="rm")

    # ---------- masthead ----------
    d.text((W // 2, 62), "Friday 27 November 2026",
           font=font(F_SERIF_B, 46), fill=NAVY, anchor="mm")
    d.line([MX, 92, W - MX, 92], fill=RULE, width=2)
    d.line([MX, 95, W - MX, 95], fill=RULE, width=1)

    # ---------- timeline strip ----------
    d.text((MX, 104), "FRIDAY, IN UTC",
           font=font(F_SANS_B, 11), fill=RED, anchor="lm")
    cell_w = (W - 2 * MX) // 6
    for i, (t, txt) in enumerate(TIMELINE):
        cx0 = MX + i * cell_w
        d.text((cx0 + 4, 122), t, font=font(F_SANS_B, 12), fill=NAVY, anchor="lm")
        for j, ln in enumerate(wrap(txt, font(F_SANS, 9), cell_w - 10)):
            d.text((cx0 + 4, 136 + j * 11), ln, font=font(F_SANS, 9),
                   fill=INK, anchor="lm")
        if i:
            d.line([cx0, 112, cx0, 148], fill=RULE, width=1)
    d.line([MX, 150, W - MX, 150], fill=NAVY, width=2)

    # ---------- features 2x2 ----------
    feat_w, feat_h = 502, 160
    feat_x0, feat_y0 = MX, 158
    for idx, f in enumerate(FEATURES):
        fx = feat_x0 + (idx % 2) * (feat_w + 4)
        fy = feat_y0 + (idx // 2) * (feat_h + 4)
        d.rectangle([fx, fy, fx + feat_w, fy + feat_h], outline=RULE, width=1)
        # tag band
        d.rectangle([fx, fy, fx + feat_w, fy + 20], fill=NAVY)
        d.text((fx + 8, fy + 10), f["tag"], font=font(F_SANS_B, 11),
               fill=(255, 255, 255), anchor="lm")
        chip = f["chip"]
        cw = font(F_SANS_B, 10).getlength(chip) + 12
        d.rectangle([fx + feat_w - cw - 6, fy + 3, fx + feat_w - 6, fy + 17],
                    fill=f["chip_color"])
        d.text((fx + feat_w - 6 - cw / 2, fy + 10), chip,
               font=font(F_SANS_B, 10), fill=(255, 255, 255), anchor="mm")
        # illustration on the right
        iw, ih = 138, 138
        ix, iy = fx + feat_w - iw - 6, fy + 26
        draw_illustration(d, f["art"], ix, iy, iw, ih)
        # headline + body on the left
        tx = fx + 8
        tw = feat_w - iw - 22
        y = fy + 28
        for ln in wrap(f["head"], font(F_SANS_B, 15), tw):
            d.text((tx, y), ln, font=font(F_SANS_B, 15), fill=INK, anchor="lm")
            y += 18
        y += 2
        for ln in wrap(f["body"], font(F_SANS, 11), tw):
            d.text((tx, y), ln, font=font(F_SANS, 11), fill=INK, anchor="lm")
            y += 13
        d.text((tx, fy + feat_h - 8), f["src"], font=font(F_SANS, 8),
               fill=GRAY, anchor="lm")

    # ---------- minis ----------
    my0 = 488
    d.text((MX, my0 + 7), "THE REST OF THE DAY — 12 MORE STORIES",
           font=font(F_SANS_B, 12), fill=NAVY, anchor="lm")
    d.line([MX, my0 + 16, W - MX, my0 + 16], fill=RULE, width=1)
    col_w = (W - 2 * MX) // 3
    row_h = 36
    for i, (head, detail) in enumerate(MINIS):
        col, row = i % 3, i // 3
        mx = MX + col * col_w
        my = my0 + 20 + row * row_h
        # number chip
        d.ellipse([mx, my + 2, mx + 20, my + 22], fill=NAVY)
        d.text((mx + 10, my + 12), str(i + 1), font=font(F_SANS_B, 11),
               fill=(255, 255, 255), anchor="mm")
        tx = mx + 26
        d.text((tx, my + 7), head, font=font(F_SANS_B, 10), fill=INK, anchor="lm")
        for j, ln in enumerate(wrap(detail, font(F_SANS, 9), col_w - 32)):
            d.text((tx, my + 19 + j * 11), ln, font=font(F_SANS, 9),
                   fill=GRAY, anchor="lm")

    # ---------- world map ----------
    map_y0, map_y1 = 652, 758
    d.text((MX, map_y0 + 6), "WHERE IT HAPPENED",
           font=font(F_SANS_B, 12), fill=NAVY, anchor="lm")
    d.line([MX, map_y0 + 15, W - MX, map_y0 + 15], fill=RULE, width=1)
    mx0, mx1 = MX, W - MX
    my0m, my1m = map_y0 + 18, map_y1

    def proj(lon, lat):
        px = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        py = my0m + (83.0 - lat) / 138.0 * (my1m - my0m)
        return (px, py)

    d.rectangle([mx0, my0m, mx1, my1m], fill=(240, 238, 230),
                outline=RULE, width=1)
    for pts in CONTINENTS.values():
        d.polygon([proj(lon, lat) for lon, lat in pts], fill=LIGHT_GRAY,
                  outline=(180, 176, 164))
    for label, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px + dx, py + dy), label, font=font(F_SANS_B, 10),
               fill=RED, anchor="lm")

    # ---------- one-liners ----------
    ol_y0 = 766
    d.text((MX, ol_y0 + 6), "ALSO ON FRIDAY 27 NOVEMBER",
           font=font(F_SANS_B, 12), fill=NAVY, anchor="lm")
    d.line([MX, ol_y0 + 15, W - MX, ol_y0 + 15], fill=RULE, width=1)
    ol_font = font(F_SANS, 9)
    ol_bold = font(F_SANS_B, 9)
    col_w2 = (W - 2 * MX) // 2
    row_h2 = 10.6
    for i, txt in enumerate(ONELINERS):
        col = 0 if i < 17 else 1
        row = i if i < 17 else i - 17
        ox = MX + col * col_w2
        oy = ol_y0 + 20 + row * row_h2
        d.text((ox, oy), f"{i + 1}.", font=ol_bold, fill=RED, anchor="lm")
        d.text((ox + 22, oy), txt, font=ol_font, fill=INK, anchor="lm")

    # ---------- date check + sources footer ----------
    fy0 = 958
    d.line([MX, fy0, W - MX, fy0], fill=NAVY, width=2)
    dc = ("DATE CHECK — LEFT OUT BECAUSE THEY BROKE BEFORE FRIDAY: GTA VI $3.79bn sales "
          "(announced 20 Nov) · SpaceX Starmind FCC approval (25 Nov) · Cairo tanker fire, "
          "31 killed (25 Nov) · Houthi strike on Aramco Jazan (26 Nov) · Europa League results (26 Nov).")
    for j, ln in enumerate(wrap(dc, font(F_SANS, 9), W - 2 * MX)):
        d.text((MX, fy0 + 10 + j * 11), ln, font=font(F_SANS, 9), fill=INK,
               anchor="lm")
    src = ("Every story here happened or was first reported on Friday 27 November 2026. "
           "CLAIM = one side's account, not independently confirmed. Sources: Reuters, AP, "
           "EU Today, Cycle News, Kitco, meclive.com, sembr.live, AJP, iqmia, cakrawala.media, "
           "zona-indonesia.com, and others cited per story.")
    for j, ln in enumerate(wrap(src, font(F_SANS, 8), W - 2 * MX)):
        d.text((MX, fy0 + 34 + j * 10), ln, font=font(F_SANS, 8), fill=GRAY,
               anchor="lm")

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
