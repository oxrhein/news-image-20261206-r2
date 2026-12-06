#!/usr/bin/env python3
"""Render entry.png for news-image-20261206 (build-time only, PIL + DejaVu).

Draws a 1024x1024 newspaper front page for Sunday 6 December 2026:
36 dated, sourced stories across 8 regions, 13 drawn scenes.
The graded entrypoint (main.py) only copies the rendered PNG.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
SOFT = (70, 70, 70)
NAVY = (18, 32, 58)
NAVY2 = (28, 48, 88)
GOLD = (198, 158, 40)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
LINE = (200, 192, 175)
CARD = (255, 255, 255)
SKY = (173, 216, 235)
SEA = (46, 110, 160)
SAND = (226, 205, 158)
GREEN = (46, 110, 62)
ORANGE = (230, 126, 34)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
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


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def para(draw, x, y, s, fnt, max_w, leading=None, fill=INK):
    lh = leading or (fnt.size + 3)
    for ln in wrap(draw, s, fnt, max_w):
        text(draw, x, y, ln, fnt, fill)
        y += lh
    return y


def rrect(draw, box, fill=None, outline=None, width=1, radius=6):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- scenes
def scene_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    for i in range(5):  # waves
        d.arc([x + 8 + i * 46, y + h - 26, x + 40 + i * 46, y + h - 6], 0, 180, fill=WHITE, width=2)
    cx, cy = x + w // 2, y + int(h * 0.34)
    d.polygon([(cx - 52, cy), (cx + 40, cy - 8), (cx + 62, cy), (cx + 40, cy + 8)], fill=(60, 60, 66))  # fuselage
    d.polygon([(cx - 8, cy), (cx - 30, cy - 22), (cx - 14, cy)], fill=(60, 60, 66))  # wing up
    d.polygon([(cx - 8, cy), (cx - 30, cy + 22), (cx - 14, cy)], fill=(60, 60, 66))  # wing down
    d.polygon([(cx + 40, cy - 6), (cx + 58, cy - 18), (cx + 52, cy - 2)], fill=(90, 90, 96))  # tail
    d.ellipse([cx + 52, cy - 3, cx + 60, cy + 3], fill=ORANGE)  # flame
    bx, by = x + w - 78, y + h - 34  # drone boat
    d.polygon([(bx, by + 8), (bx + 58, by + 8), (bx + 50, by + 18), (bx + 8, by + 18)], fill=ORANGE)
    d.rectangle([bx + 18, by - 2, bx + 40, by + 8], fill=WHITE)
    text(d, x + 8, y + 6, "STRAIT OF HORMUZ", font(FONTB, 13), fill=NAVY)


def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 180))
    d.polygon([(x, y + h), (x + 70, y + 18), (x + 150, y + h)], fill=(150, 110, 70))
    d.polygon([(x + 90, y + h), (x + 170, y + 8), (x + w, y + h)], fill=(120, 88, 56))
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(96, 74, 48))
    d.pieslice([x + w // 2 - 26, y + h - 52, x + w // 2 + 26, y + h], 180, 360, fill=(20, 16, 12))
    d.rectangle([x + 12, y + h - 26, x + 52, y + h - 12], fill=(200, 60, 40))  # truck
    d.ellipse([x + 18, y + h - 12, x + 26, y + h - 4], fill=INK)
    d.ellipse([x + 38, y + h - 12, x + 46, y + h - 4], fill=INK)
    text(d, x + 8, y + 6, "REKO DIQ, PAKISTAN", font(FONTB, 13), fill=(90, 50, 20))


def scene_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 58, 58))
    d.pieslice([x + 14, y + 8, x + w - 14, y + h + 30], 180, 360, fill=(12, 12, 12))
    for i, (fx, fh, col) in enumerate([(0.30, 46, (255, 120, 0)), (0.45, 60, (255, 170, 0)), (0.60, 40, (255, 90, 0))]):
        fx = x + int(w * fx)
        d.polygon([(fx - 16, y + h - 8), (fx, y + h - 8 - fh), (fx + 16, y + h - 8)], fill=col)
    d.ellipse([x + w // 2 - 22, y + 14, x + w // 2 + 2, y + 38], fill=(150, 150, 150))
    d.ellipse([x + w // 2 + 4, y + 6, x + w // 2 + 26, y + 28], fill=(170, 170, 170))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 30, 30))
    d.rectangle([x + 6, y + 6, x + 138, y + 22], fill=(12, 12, 12))
    text(d, x + 8, y + 8, "FUJIAN TUNNEL FIRE", font(FONTB, 12), fill=WHITE)


def scene_marbles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 222))
    d.rectangle([x + 28, y + 26, x + 108, y + h - 14], fill=(40, 90, 160))  # drum
    d.ellipse([x + 28, y + 16, x + 108, y + 36], fill=(70, 130, 200))
    d.ellipse([x + 28, y + h - 24, x + 108, y + h - 4], fill=(30, 70, 130))
    cols = [(220, 40, 40), (40, 120, 220), (40, 180, 80), (240, 200, 40), (220, 40, 40), (40, 120, 220)]
    for i, c in enumerate(cols):
        mx = x + 130 + (i % 3) * 30
        my = y + 30 + (i // 3) * 30
        d.ellipse([mx, my, mx + 22, my + 22], fill=c, outline=WHITE, width=2)
    d.rectangle([x + 130, y + h - 30, x + w - 12, y + h - 10], fill=(150, 110, 60))
    text(d, x + 8, y + 6, "GAMBIA VOTES", font(FONTB, 13), fill=(20, 70, 40))


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    d.polygon([(x + 40, y + 30), (x + w - 40, y + 30), (x + w // 2, y + 8)], fill=NAVY2)
    d.rectangle([x + 44, y + 30, x + w - 44, y + h - 10], fill=WHITE, outline=LINE)
    for i in range(4):
        cx = x + 58 + i * 38
        d.rectangle([cx, y + 38, cx + 12, y + h - 16], fill=(180, 180, 180))
    d.rectangle([x + w - 34, y + 8, x + w - 31, y + 52], fill=(90, 90, 90))
    for i in range(3):
        d.rectangle([x + w - 31, y + 10 + i * 8, x + w - 12, y + 15 + i * 8],
                    fill=RED if i % 2 == 0 else WHITE)
    d.rectangle([x + w - 31, y + 10, x + w - 22, y + 18], fill=NAVY2)
    d.rectangle([x + 6, y + h - 24, x + 132, y + h - 8], fill=WHITE)
    text(d, x + 8, y + h - 22, "FORT HOOD, TEXAS", font(FONTB, 12), fill=NAVY)


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    for i, (bx, bw, bh) in enumerate([(8, 44, 62), (58, 36, 84), (100, 48, 58), (154, 40, 76)]):
        d.rectangle([x + bx, y + h - 10 - bh, x + bx + bw, y + h - 10], fill=(90, 95, 105))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([x + bx + 6 + wx * 16, y + h - 10 - bh + 8 + wy * 18,
                             x + bx + 14 + wx * 16, y + h - 10 - bh + 18 + wy * 18], fill=(255, 220, 120))
    ex, ey = x + w - 58, y + 22
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([ex, ey, ex + int(26 * math.cos(a)), ey + int(26 * math.sin(a))], fill=ORANGE, width=4)
    d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=(255, 200, 40))
    d.ellipse([x + 20, y + 10, x + 52, y + 34], fill=(120, 120, 120))
    d.ellipse([x + 40, y + 2, x + 66, y + 22], fill=(140, 140, 140))
    d.rectangle([x + 6, y + 6, x + 52, y + 22], fill=WHITE)
    text(d, x + 8, y + 8, "KYIV", font(FONTB, 13), fill=INK)

def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=SEA)
    for i in range(4):
        d.arc([x + 10 + i * 52, y + h - 30, x + 44 + i * 52, y + h - 10], 0, 180, fill=WHITE, width=2)
    d.polygon([(x + 60, y + 46), (x + 170, y + 34), (x + 178, y + 52), (x + 68, y + 64)], fill=(120, 70, 40))  # hull
    d.rectangle([x + 96, y + 18, x + 102, y + 40], fill=(90, 60, 40))
    d.ellipse([x + 30, y + h - 44, x + 54, y + h - 20], outline=ORANGE, width=5)  # life ring
    d.ellipse([x + 150, y + h - 52, x + 162, y + h - 40], fill=(30, 30, 30))
    d.ellipse([x + 168, y + h - 46, x + 180, y + h - 34], fill=(30, 30, 30))
    text(d, x + 8, y + 6, "OFF TUNISIA", font(FONTB, 13), fill=NAVY)


def scene_nigeria(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 170))
    d.rectangle([x, y + int(h * 0.66), x + w, y + h], fill=(120, 160, 90))
    for hx, hy in [(24, 58), (86, 66), (148, 56)]:
        d.rectangle([x + hx, y + hy, x + hx + 40, y + hy + 22], fill=(200, 170, 120))
        d.polygon([(x + hx - 4, y + hy), (x + hx + 20, y + hy - 20), (x + hx + 44, y + hy)], fill=(150, 80, 40))
    d.ellipse([x + w - 52, y + 10, x + w - 14, y + 48], fill=RED)
    d.polygon([(x + w - 33, y + 48), (x + w - 27, y + 48), (x + w - 30, y + 62)], fill=RED)
    d.ellipse([x + w - 40, y + 20, x + w - 26, y + 34], fill=WHITE)
    text(d, x + 8, y + 6, "PLATEAU STATE", font(FONTB, 13), fill=(20, 70, 30))


def scene_tents(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 190, 210))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(110, 140, 170))
    for tx in [14, 74, 134]:
        d.polygon([(x + tx, y + 66), (x + tx + 26, y + 34), (x + tx + 52, y + 66)], fill=(240, 240, 235))
        d.line([x + tx + 26, y + 34, x + tx + 26, y + 66], fill=(150, 150, 150), width=1)
    for i in range(6):
        rx = x + 12 + i * 34
        d.line([rx, y + 4, rx - 10, y + 30], fill=(60, 100, 160), width=2)
    d.ellipse([x + 20, y + h - 22, x + 80, y + h - 10], fill=(90, 120, 160))
    d.ellipse([x + 120, y + h - 20, x + 190, y + h - 10], fill=(90, 120, 160))
    d.rectangle([x + 6, y + 6, x + 52, y + 22], fill=WHITE)
    text(d, x + 8, y + 8, "GAZA", font(FONTB, 13), fill=NAVY)


def scene_race(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 240))
    d.rectangle([x, y + int(h * 0.55), x + w, y + int(h * 0.82)], fill=(50, 50, 54))
    for i in range(8):
        d.rectangle([x + 10 + i * 26, y + int(h * 0.66), x + 22 + i * 26, y + int(h * 0.70)], fill=WHITE)
    cx, cy = x + w // 2 - 52, y + int(h * 0.42)
    d.polygon([(cx + 96, cy - 6), (cx + 118, cy - 6), (cx + 118, cy + 6), (cx + 96, cy + 6)], fill=(180, 30, 30))  # wing
    d.polygon([(cx, cy), (cx + 26, cy - 12), (cx + 78, cy - 10), (cx + 104, cy + 2), (cx + 78, cy + 10), (cx + 20, cy + 10)], fill=(200, 30, 30))
    d.ellipse([cx + 18, cy + 2, cx + 40, cy + 20], fill=INK)
    d.ellipse([cx + 74, cy + 2, cx + 96, cy + 20], fill=INK)
    d.ellipse([cx + 23, cy + 7, cx + 35, cy + 15], fill=(120, 120, 120))
    d.ellipse([cx + 79, cy + 7, cx + 91, cy + 15], fill=(120, 120, 120))
    for i in range(4):  # chequered flag
        for j in range(3):
            d.rectangle([x + w - 34 + i * 8, y + 8 + j * 8, x + w - 26 + i * 8, y + 16 + j * 8],
                        fill=INK if (i + j) % 2 == 0 else WHITE)
    text(d, x + 8, y + 6, "YAS MARINA", font(FONTB, 13), fill=NAVY)


def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 244))
    bx, by = x + 22, y + 16
    bw, bh = w - 40, h - 34
    for i in range(4):
        gy = by + i * (bh // 3)
        d.line([bx, gy, bx + bw, gy], fill=(210, 212, 216), width=1)
    bars = [(0.55, (120, 120, 120)), (0.70, (120, 120, 120)), (0.42, (120, 120, 120)), (0.30, (120, 120, 120))]
    for i, (frac, col) in enumerate(bars):
        bh2 = int(bh * frac)
        d.rectangle([bx + 8 + i * 44, by + bh - bh2, bx + 36 + i * 44, by + bh], fill=col)
    pts = [(bx + 8, by + bh - int(bh * 0.55)), (bx + 52, by + bh - int(bh * 0.68)),
           (bx + 96, by + bh - int(bh * 0.40)), (bx + 140, by + bh - int(bh * 0.28)),
           (bx + 184, by + bh - int(bh * 0.12))]
    d.line(pts, fill=RED, width=4)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] - 2), (pts[-1][0] - 4, pts[-1][1] + 10)], fill=RED)
    d.rectangle([x + 6, y + 6, x + 132, y + 22], fill=WHITE)
    text(d, x + 8, y + 8, "US JOBS: -6,000", font(FONTB, 13), fill=RED)


def scene_henna(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 238, 214))
    cx, cy = x + w // 2, y + h // 2 + 4
    for r, col in [(44, (150, 80, 30)), (34, (178, 110, 50)), (24, (150, 80, 30))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(150, 80, 30))
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.ellipse([cx + int(54 * math.cos(a)) - 4, cy + int(54 * math.sin(a)) - 4,
                   cx + int(54 * math.cos(a)) + 4, cy + int(54 * math.sin(a)) + 4], fill=(178, 110, 50))
    d.arc([x + 12, y + h - 34, x + 60, y + h - 6], 180, 360, fill=(150, 80, 30), width=3)
    d.arc([x + w - 60, y + 8, x + w - 12, y + 36], 0, 180, fill=(150, 80, 30), width=3)
    d.rectangle([x + 6, y + h - 22, x + 138, y + h - 6], fill=WHITE)
    text(d, x + 8, y + h - 20, "MEHNDI • UNESCO", font(FONTB, 12), fill=(120, 60, 20))


def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx, sy in [(20, 14), (70, 26), (130, 10), (180, 30), (100, 40)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    d.polygon([(x, y + h), (x + 80, y + int(h * 0.62)), (x + 170, y + h)], fill=(90, 70, 50))
    d.polygon([(x + 110, y + h), (x + 190, y + int(h * 0.70)), (x + w, y + h)], fill=(70, 55, 40))
    for i in range(3):
        tx = x + 30 + i * 60
        d.arc([tx, y + 26, tx + 60, y + 66], 180, 360, fill=ORANGE, width=3)
        d.ellipse([tx + 52, y + 26, tx + 60, y + 34], fill=(255, 200, 60))
    text(d, x + 8, y + h - 22, "RED SEA • FARASAN", font(FONTB, 12), fill=(255, 220, 150))


SCENES = {"jet": scene_jet, "mine": scene_mine, "tunnel": scene_tunnel, "marbles": scene_marbles,
          "court": scene_court, "kyiv": scene_kyiv, "boat": scene_boat, "nigeria": scene_nigeria,
          "tents": scene_tents, "race": scene_race, "chart": scene_chart, "henna": scene_henna,
          "missile": scene_missile}

# ---------------------------------------------------------------- data
# (scene_key, headline, deck, source, region)
LEAD = ("jet", "F-16 DOWN OFF OMAN — DRONE BOAT SAVES PILOT",
        "A US Air Force F-16 went down near the Strait of Hormuz; an uncrewed drone boat pulled the pilot from the sea. The crash, on Friday, dominated the day's reporting.",
        "Reuters / India Today", "Middle East")

CARDS = [
    ("mine", "8 DEAD, 30 HELD IN PAKISTAN MINE ATTACK",
     "Baloch militants stormed the Reko Diq camp on Friday night.", "Reuters", "South Asia"),
    ("tunnel", "TUNNEL FIRE IN CHINA KILLS 26",
     "A truck tyre caught fire in the Jikeng tunnel, Fujian.", "Jist / wires", "East Asia"),
    ("marbles", "GAMBIA VOTES WITH MARBLES",
     "Voters dropped glass marbles into drums; results due today.", "Jist / wires", "Africa"),
    ("court", "US ARMY EXECUTES HASAN BY FIRING SQUAD",
     "First US military execution in 65 years; he killed 13 at Fort Hood.", "NDTV / AP", "North America"),
    ("kyiv", "RUSSIA POUNDS KYIV — TWO DEAD",
     "Overnight strikes hit the capital; allies press Moscow on talks.", "Wires", "Europe"),
    ("boat", "23 MIGRANTS DIE OFF TUNISIA",
     "A Mediterranean crossing went down; four were children.", "Wires", "Africa"),
    ("nigeria", "30 KILLED IN NIGERIA'S PLATEAU STATE",
     "Attacks killed at least 30; 50 more died across central Nigeria.", "Wires", "Africa"),
    ("tents", "FLOODS SWAMP TENT CAMPS IN GAZA",
     "Rain flooded camps housing about 1.4 million displaced people.", "Vocemundi", "Middle East"),
    ("race", "F1 FINALE TODAY IN ABU DHABI",
     "Season ends at Yas Marina: Hadjar on pole, Antonelli champion.", "Formula1.com", "Middle East"),
    ("chart", "US LOST 6,000 JOBS IN NOVEMBER",
     "Payrolls fell instead of growing, the November report showed.", "Jist / wires", "North America"),
    ("henna", "INDIA'S MEHNDI JOINS UNESCO LIST",
     "Henna traditions join UNESCO's heritage list.", "UNESCO / wires", "South Asia"),
    ("missile", "SAUDI COALITION HITS HOUTHIS",
     "A 'decisive military response' after attacks on Saudi territory.", "Vocemundi", "Middle East"),
]

MORE = [
    ("Bolton jailed 6 months", "ex-Trump adviser sentenced. — AP"),
    ("Waltz is press secretary", "Trump named UN envoy Mike Waltz. — Wires"),
    ("Hegseth wants $1.5tn", "defence chief urges huge budget. — Reuters"),
    ("China satellite weapon", "US admiral cites orbital test. — Reuters"),
    ("Araghchi at Doha Forum", "Iran targets US bases, he said. — Al Jazeera"),
    ("Blast in southern France", "one dead, four injured. — Wires"),
    ("Syrian jailed in Netherlands", "12 years for an ISIS role. — Wires"),
    ("Greek tax site hacked", "briefly knocked offline. — Wires"),
    ("Hackers used AI", "China-linked breach of US agencies. — NYT"),
    ("NYC subway attack", "chef dies; a 12-year-old charged. — AP"),
    ("Unrest in Papua New Guinea", "protests leave dead. — Wires"),
    ("Australia bushfire risk", "heatwave threatens south-east. — Wires"),
    ("Abiy to lead Ethiopia", "set to be head of state. — Wires"),
    ("Belarus amnesty", "women prisoners to go home. — Wires"),
    ("France halves Russian visas", "cut coming in 2025–2027. — Wires"),
    ("US audits H-1B visas", "PERM programmes checked for fraud. — Hindu"),
    ("EU urges talks date", "Russia pressed to set a date. — Wires"),
    ("50 more die in Nigeria", "armed attacks in central Nigeria. — Wires"),
    ("Bollywood box office", "Maatrubhumi vs Eetha grows. — India Today"),
    ("India passes quota Bill", "delimitation Bill goes to states. — HT"),
    ("Huang faces Senate", "Nvidia chief grilled. — BBC"),
    ("1971 painting returns", "surrender art back on display. — Wires"),
    ("Bangkok tide warning", "high tides due 8–17 Dec. — DDPM"),
]

# ---------------------------------------------------------------- layout
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_title = font(FONTSB, 40)
    f_date = font(FONTB, 17)
    f_sub = font(FONT, 15)
    f_lead_h = font(FONTB, 25)
    f_lead_b = font(FONT, 15)
    f_card_h = font(FONTB, 14)
    f_card_b = font(FONT, 12)
    f_src = font(FONTB, 10)
    f_list = font(FONT, 12)
    f_list_h = font(FONTB, 12)
    f_foot = font(FONT, 12)

    # Masthead
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=GOLD)
    text(d, W // 2, 8, "THE WORLD IN ONE PAGE", f_title, fill=WHITE, anchor="ma")
    text(d, W // 2, 56, "SUNDAY 6 DECEMBER 2026  •  36 STORIES  •  8 REGIONS  •  13 DRAWN SCENES",
         f_date, fill=(220, 200, 130), anchor="ma")

    # Lead story
    lx, ly, lw, lh = 24, 96, 976, 172
    rrect(d, [lx, ly, lx + lw, ly + lh], fill=CARD, outline=LINE, width=1, radius=8)
    sx, sy, sw, sh = lx + 12, ly + 12, 360, lh - 24
    SCENES[LEAD[0]](d, sx, sy, sw, sh)
    d.rectangle([sx, sy, sx + sw, sy + sh], outline=LINE, width=1)
    tx = sx + sw + 16
    tw = lx + lw - 16 - (tx - lx)
    y = ly + 14
    y = para(d, tx, y, LEAD[1], f_lead_h, tw, leading=29)
    y += 4
    y = para(d, tx, y, LEAD[2], f_lead_b, tw, leading=19)
    y += 6
    text(d, tx, y, "Source: " + LEAD[3] + "  •  " + LEAD[4] + "  •  Reported 6 Dec 2026", f_src, fill=RED)

    # Scene cards: 4 cols x 3 rows
    cw, ch, gap = 238, 148, 8
    gx, gy = 24, 276
    for i, (key, head, deck, src, region) in enumerate(CARDS):
        cx = gx + (i % 4) * (cw + gap)
        cy = gy + (i // 4) * (ch + gap)
        rrect(d, [cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=1, radius=6)
        SCENES[key](d, cx + 6, cy + 6, cw - 12, 68)
        y = cy + 76
        y = para(d, cx + 8, y, head, f_card_h, cw - 16, leading=14)
        y = para(d, cx + 8, y + 1, deck, f_card_b, cw - 16, leading=12, fill=SOFT)
        text(d, cx + 8, cy + ch - 12, src + " • " + region, f_src, fill=(110, 110, 110))

    # More of the day
    my = gy + 3 * ch + 2 * gap + 10
    text(d, 24, my, "MORE OF THE DAY — SUNDAY 6 DECEMBER 2026", font(FONTB, 15), fill=NAVY)
    d.line([24, my + 22, W - 24, my + 22], fill=NAVY, width=2)
    ly0 = my + 28
    col_w = 478
    for i, (head, body) in enumerate(MORE):
        col = i // 12
        row = i % 12
        x = 24 + col * (col_w + 20)
        y = ly0 + row * 15
        text(d, x, y, "▪ " + head + " — ", f_list_h, fill=INK)
        hw = d.textlength("▪ " + head + " — ", font=f_list_h)
        text(d, x + hw, y, body, f_list, fill=SOFT)

    # Footer
    fy = ly0 + 12 * 15 + 6
    d.line([24, fy, W - 24, fy], fill=LINE, width=1)
    text(d, W // 2, fy + 8,
         "36 stories, all dated 6 December 2026 and sourced — Reuters, AP, Al Jazeera, UNESCO, Formula1.com and wires. "
         "Drawn scenes picture the story they label.", f_foot, fill=SOFT, anchor="ma")
    text(d, W // 2, fy + 26, "THE WORLD IN ONE PAGE  •  6 DECEMBER 2026", font(FONTB, 12), fill=NAVY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
