#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY - Thursday 3 December 2026 (1024x1024 PNG).
Fresh build for news-image-20261203. Stdlib + PIL only, fully deterministic.
Layout: masthead / lead / 10 featured (2 cols x 5) / world map / ALSO ON (19) /
markets strip / footer. 11 featured + 19 ALSO ON = 30 stories, 6 continents."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (40, 40, 40)
BLUE = (30, 70, 130)
MAP_LAND = (214, 205, 184)
MAP_SEA = (226, 235, 240)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

F_MAST = font(SERIF_B, 56)
F_SUB = font(SANS_B, 15)
F_LEAD_H = font(SERIF_B, 33)
F_LEAD_B = font(SERIF, 15)
F_KICK = font(SANS_B, 11)
F_HEAD = font(SERIF_B, 15)
F_BODY = font(SANS, 11)
F_BODY_B = font(SANS_B, 11)
F_ALSO = font(SANS, 11)
F_ALSO_B = font(SANS_B, 11)
F_MAP_T = font(SANS_B, 12)
F_MAP_L = font(SANS_B, 10)
F_MKT = font(SANS_B, 12)
F_FOOT = font(SANS, 10)

def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------------- data ----------------
LEAD = ("BUFFETT DIES AT 96",
        "Warren Buffett, the 'Oracle of Omaha' who built Berkshire Hathaway into "
        "an empire and pledged to give away more than 99% of his fortune, died "
        "peacefully on Tuesday aged 96. Tributes poured in from world leaders.",
        "OMAHA")

FEATURED = [
    ("KYIV MALL HIT, 4 KILLED", "KYIV",
     "A Russian missile struck a shopping centre in Kyiv's Obolon district, the third "
     "straight day of daytime strikes on the capital. At least 33 civilians have been "
     "killed in three days."),
    ("HUANG GRILLED ON CHINA CHIPS", "WASHINGTON",
     "Nvidia chief Jensen Huang told the Senate he believes Nvidia chips were smuggled "
     "to China. Senators from both parties grilled him for three hours."),
    ("EPSTEIN FILES BILL HEADS TO TRUMP", "WASHINGTON",
     "The Senate passed the Epstein Files Transparency Act II by unanimous consent, "
     "letting victims and state attorneys general sue to force the release of files."),
    ("KIM ENDS FIRST STATE VISIT TO CHINA", "BEIJING",
     "Kim Jong Un told Xi Jinping that building the closest ties with China is a top "
     "foreign-policy priority, as his first state visit to Beijing ended in Tianjin."),
    ("INDIA VOTES TO EXPAND PARLIAMENT", "NEW DELHI",
     "The upper house approved bills raising the lower house to nearly 850 seats from "
     "543, redrawing constituencies and reserving a third of seats for women."),
    ("STRONGEST EL NINO ON RECORD", "GENEVA",
     "The UN weather agency says the current El Nino is the strongest since records "
     "began in 1950 and will peak in December or January, threatening food supplies."),
    ("TANKER HITS MINE IN HORMUZ", "STRAIT OF HORMUZ",
     "An oil tanker exploded after hitting a sea mine. Iran says more tankers were hit "
     "as the US blockade of its ports turned back 163 vessels."),
    ("HOUTHI MISSILE HITS RIYADH", "RIYADH",
     "A Houthi missile targeted central Riyadh; falling debris injured four. "
     "Four Syrian officers, including the navy commander, were killed in a "
     "Houthi attack on a Saudi naval base."),
    ("ETHIOPIA GOES PRESIDENTIAL", "ADDIS ABABA",
     "Parliament approved a shift from a parliamentary to a presidential system in "
     "2027. Prime Minister Abiy Ahmed is expected to become president in April."),
    ("BITCOIN SINKS BELOW $2 TRILLION", "NEW YORK",
     "Bitcoin fell 9% after Big Tech and the NSA urged quantum-resistant encryption. "
     "The crypto market dropped below $2 trillion; gold rose."),
]

ALSO_ON = [
    ("GAZA", "500 troops to deploy within 60 days"),
    ("GAZA", "Floods hit 20,000+ tents; boy drowns"),
    ("JERUSALEM", "Eisenkot closer to forming government"),
    ("BRUSSELS", "Rubio warns Ukraine war could spread"),
    ("MOSCOW", "UK, French envoys summoned over call"),
    ("KATHMANDU", "3,915 flood missing declared dead"),
    ("WAMENA", "At least 17 killed in Papua unrest"),
    ("OFF MAURITANIA", "100+ feared dead off Mauritania"),
    ("TURKANA", "Kenya begins commercial oil output"),
    ("PORT MORESBY", "PNG rejects Bougainville vote"),
    ("KHARTOUM", "UAE quits Sudan peace Quad"),
    ("CARACAS", "Gonzalez returns from exile"),
    ("TIJUANA", "Record storm floods California"),
    ("FORT HOOD", "Execution set for Saturday"),
    ("WASHINGTON", "Court weighs AR-15 rifle bans"),
    ("WASHINGTON", "Trump signs permitting reform law"),
    ("OTTAWA", "Carney drops 2030 climate target"),
    ("BEIJING", "China tested a weapon in orbit"),
    ("OSLO", "Nobel Peace chair ousted"),
]

MARKETS = ("MARKETS  ·  Nasdaq +0.3%   S&P 500 flat   Dow -0.2%   ·   "
           "Bitcoin -9%   Crypto below $2tn   Gold up   ·   "
           "Yen 160.9/$   US 10-yr yield above 5%")

# lon/lat polygons (rough equirectangular continents)
CONTINENTS = [
    [(-168,66),(-150,70),(-130,71),(-110,73),(-95,80),(-85,76),(-75,72),(-65,60),(-55,52),(-60,47),(-70,42),(-76,35),(-81,26),(-84,30),(-90,21),(-97,16),(-94,17),(-105,20),(-112,24),(-117,32),(-125,40),(-124,48),(-130,55),(-145,60),(-158,58),(-165,60),(-168,66)],
    [(-60,60),(-45,60),(-40,64),(-30,68),(-22,70),(-25,76),(-40,76),(-55,74),(-58,68),(-60,60)],
    [(-80,10),(-77,4),(-70,0),(-60,-2),(-50,-4),(-40,-6),(-35,-8),(-40,-15),(-45,-23),(-50,-28),(-57,-34),(-62,-40),(-66,-47),(-70,-52),(-73,-45),(-73,-35),(-72,-20),(-77,-12),(-81,-5),(-80,2),(-80,10)],
    [(-17,15),(-16,21),(-10,29),(-5,35),(0,36),(10,37),(20,32),(30,31),(34,28),(37,22),(43,12),(48,11),(51,10),(44,0),(40,-8),(36,-18),(32,-26),(28,-33),(20,-35),(16,-28),(12,-18),(9,0),(9,4),(4,6),(-8,5),(-13,8),(-17,15)],
    [(-10,36),(-2,37),(0,39),(3,42),(7,44),(10,44),(12,46),(15,44),(19,42),(23,40),(26,38),(30,36),(33,36),(36,36),(40,38),(44,39),(48,40),(50,45),(55,50),(60,55),(65,60),(70,68),(75,72),(85,75),(100,76),(115,73),(130,72),(145,72),(160,70),(170,67),(178,65),(170,62),(162,60),(158,55),(150,59),(142,55),(140,45),(135,43),(130,40),(127,35),(122,32),(120,28),(115,22),(110,18),(108,12),(105,8),(103,2),(100,6),(97,10),(94,16),(90,22),(88,22),(85,18),(80,10),(77,8),(75,15),(72,20),(68,23),(62,25),(57,26),(54,27),(50,29),(48,30),(44,30),(40,32),(36,36),(33,36),(30,36),(26,38),(22,40),(18,40),(14,38),(10,38),(6,37),(0,36)],
    [(113,-22),(114,-28),(115,-33),(120,-34),(126,-32),(130,-32),(135,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-22),(146,-19),(142,-11),(140,-17),(136,-12),(132,-12),(128,-14),(124,-14),(120,-20),(116,-20),(113,-22)],
    [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(-2,51),(-5,50)],
    [(130,31),(132,33),(135,34),(137,35),(139,37),(141,39),(142,42),(144,44),(142,42),(140,39),(138,36),(136,34),(133,33),(130,31)],
]

DOTS = [  # (lon, lat, label or None, label dx, dy)
    (-96, 41, "OMAHA", -52, -10), (-77, 39, "WASHINGTON", -78, 8),
    (30, 50, "KYIV", 6, -9), (116, 40, "BEIJING", 6, -9),
    (77, 28, "NEW DELHI", 6, 2), (6, 46, None, 0, 0),
    (56, 26, "HORMUZ", 6, 6), (47, 25, None, 0, 0),
    (39, 9, "ADDIS ABABA", -78, 8), (34, 31, None, 0, 0),
    (85, 28, None, 0, 0), (139, -4, "WAMENA", -52, 6),
    (-67, 10, "CARACAS", 6, -4), (-76, 45, "OTTAWA", -8, -14),
    (11, 60, "OSLO", -32, -12), (147, -9, "PORT MORESBY", -92, -10),
    (32, 15, None, 0, 0), (-117, 32, "TIJUANA", -58, -4),
    (0, 51, None, 0, 0), (140, 36, "TOKYO", 6, -9),
]

# ---------------- render ----------------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 34  # margin

def rule(y, w=3):
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=w)

# masthead
y = 26
t = "THE WORLD IN ONE DAY"
d.text(((W - d.textlength(t, font=F_MAST)) / 2, y), t, font=F_MAST, fill=INK)
y += 72
sub = "THURSDAY 3 DECEMBER 2026  ·  30 STORIES  ·  6 CONTINENTS"
d.text(((W - d.textlength(sub, font=F_SUB)) / 2, y), sub, font=F_SUB, fill=RED)
y += 26
rule(y)
y += 8

# lead story
d.text((MX, y), "THE DAY'S BIGGEST STORY", font=F_KICK, fill=RED)
y += 17
lh, lb, ldl = LEAD
d.text((MX, y), lh, font=F_LEAD_H, fill=INK)
y += 42
for ln in wrap(d, lb, F_LEAD_B, W - 2 * MX):
    d.text((MX, y), ln, font=F_LEAD_B, fill=INK)
    y += 19
y += 4
d.text((MX, y), "— " + ldl, font=F_BODY_B, fill=GREY)
y += 16
rule(y, 2)
y += 10

# featured grid 2 cols x 5 rows
col_w = (W - 2 * MX - 24) // 2
row_h = 64
for i, (h, dl, b) in enumerate(FEATURED):
    cx = MX + (i % 2) * (col_w + 24)
    cy = y + (i // 2) * row_h
    d.text((cx, cy), dl + "  —  ", font=F_KICK, fill=RED)
    tw = d.textlength(dl + "  —  ", font=F_KICK)
    d.text((cx + tw, cy), h, font=F_HEAD, fill=INK)
    # body, 2 lines max
    lines = wrap(d, b, F_BODY, col_w)[:2]
    by = cy + 20
    for ln in lines:
        d.text((cx, by), ln, font=F_BODY, fill=INK)
        by += 14
y += 5 * row_h + 4
rule(y, 2)
y += 8

# map section
d.text((MX, y), "WHERE IT HAPPENED", font=F_MAP_T, fill=INK)
d.text((W - MX - d.textlength("20 DATELINES", font=F_MAP_T), y),
       "20 DATELINES", font=F_MAP_T, fill=RED)
y += 20
map_x, map_y, map_w, map_h = MX, y, W - 2 * MX, 168
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=MAP_SEA,
            outline=RULE, width=1)

def proj(lon, lat):
    px = map_x + (lon + 180) / 360.0 * map_w
    py = map_y + (90 - lat) / 180.0 * map_h
    return (px, py)

for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=MAP_LAND, outline=(150, 140, 120))
for lon, lat, lab, dx, dy in DOTS:
    px, py = proj(lon, lat)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    if lab:
        d.text((px + dx, py + dy), lab, font=F_MAP_L, fill=INK)
y = map_y + map_h + 10
rule(y, 2)
y += 8

# ALSO ON — 3 columns
d.text((MX, y), "ALSO ON THURSDAY 3 DECEMBER", font=F_MAP_T, fill=INK)
y += 20
col_w3 = (W - 2 * MX - 2 * 20) // 3
rows3 = 7
for i, (dl, txt) in enumerate(ALSO_ON):
    cx = MX + (i // rows3) * (col_w3 + 20)
    cy = y + (i % rows3) * 15
    pre = "• " + dl + ": "
    tw = d.textlength(pre, font=F_ALSO_B)
    while txt and d.textlength(txt, font=F_ALSO) > col_w3 - tw:
        txt = txt[:-1].rstrip()
    if txt != ALSO_ON[i][1]:
        txt += "…"
    d.text((cx, cy), pre, font=F_ALSO_B, fill=RED)
    d.text((cx + tw, cy), txt, font=F_ALSO, fill=INK)
y += rows3 * 15 + 6
rule(y, 2)
y += 8

# markets strip
d.rectangle([MX, y, W - MX, y + 26], fill=INK)
mt = MARKETS
d.text(((W - d.textlength(mt, font=F_MKT)) / 2, y + 6), mt, font=F_MKT,
       fill=(247, 243, 234))
y += 34
# footer
foot = ("Sources: Reuters · BBC · AP · CNBC · Al Jazeera · France 24 · The Guardian · Yonhap · UPI   —   "
        "All stories reported on Thursday 3 December 2026 (UTC)")
d.text(((W - d.textlength(foot, font=F_FOOT)) / 2, y), foot, font=F_FOOT, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
