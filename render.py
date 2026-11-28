#!/usr/bin/env python3
"""Draw the 28 Nov 2026 news-image entry, 1024x1024.

Fresh design for this edition: masthead with dateline, one lead panel
with a casualty chip, eight numbered story tiles in two columns, and an
"also today" strip. Stories verified against live reporting on 28 Nov
2026 (Reuters, BBC, Guardian, One Turn day digest, AP via wires).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (9, 14, 24)
PANEL = (19, 29, 48)
TILE = (23, 36, 58)
PAPER = (238, 240, 247)
MUTED = (164, 175, 194)
AMBER = (243, 184, 6)
RED = (229, 88, 47)
TEAL = (47, 197, 183)
BLUE = (92, 142, 240)
LILAC = (169, 131, 246)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_KICK = font("DejaVuSans-Bold.ttf", 20)
F_DATE = font("DejaVuSans-Bold.ttf", 54)
F_DAY = font("DejaVuSans.ttf", 22)
F_TAG = font("DejaVuSans-Bold.ttf", 18)
F_LEAD = font("DejaVuSans-Bold.ttf", 29)
F_BODY = font("DejaVuSans.ttf", 19)
F_CHIP = font("DejaVuSans-Bold.ttf", 17)
F_NO = font("DejaVuSans-Bold.ttf", 16)
F_TTAG = font("DejaVuSans-Bold.ttf", 14)
F_THEAD = font("DejaVuSans-Bold.ttf", 19)
F_TBODY = font("DejaVuSans.ttf", 16)
F_ALSO_T = font("DejaVuSans-Bold.ttf", 15)
F_ALSO = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 13)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, face, width):
    lines = []
    for part in text.split("\n"):
        line = ""
        for word in part.split():
            cand = (line + " " + word).strip()
            if d.textlength(cand, font=face) <= width:
                line = cand
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def block(x, y, rows, face, colour, gap):
    for row in rows:
        d.text((x, y), row, font=face, fill=colour)
        y += gap
    return y


# ---------- masthead ----------
d.text((36, 22), "THE WORLD IN ONE PAGE", font=F_KICK, fill=AMBER)
d.text((36, 48), "28 NOVEMBER 2026", font=F_DATE, fill=PAPER)
day = "SATURDAY"
d.text((W - 36 - d.textlength(day, font=F_DAY), 34), day,
       font=F_DAY, fill=MUTED)
d.text((W - 36 - d.textlength("make.fun · news-image-20261128",
       font=F_FOOT), 64), "make.fun · news-image-20261128",
       font=F_FOOT, fill=MUTED)
d.rectangle([0, 104, W, 107], fill=AMBER)

# ---------- lead: Afghanistan ----------
LX, LY, LW, LH = 36, 124, 952, 168
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=14, fill=PANEL)
d.rectangle([LX, LY + 14, LX + 6, LY + LH - 14], fill=RED)
d.text((LX + 26, LY + 13), "LEAD  •  AFGHANISTAN", font=F_TAG, fill=RED)
head = "Blast beside a school kills 10, wounds 110"
y = block(LX + 26, LY + 40, wrap(head, F_LEAD, LW - 52),
          F_LEAD, PAPER, 35)
body = ("An explosives depot beside a middle school in Asadabad, Kunar, "
        "blows up; most of the victims are children. Officials blame "
        "carelessness at the depot.")
block(LX + 26, y + 5, wrap(body, F_BODY, LW - 52), F_BODY, MUTED, 25)
chip = "10 KILLED · 110 HURT"
cw = d.textlength(chip, font=F_CHIP) + 28
d.rounded_rectangle([LX + LW - cw - 16, LY + 13, LX + LW - 16, LY + 41],
                    radius=8, fill=AMBER)
d.text((LX + LW - cw - 2, LY + 17), chip, font=F_CHIP, fill=BG)

# ---------- eight tiles ----------
stories = [
    ("UKRAINE", TEAL,
     "Russia claims 1,246 drones downed",
     "A record night, Moscow says; nine killed in Ukraine and Kyiv "
     "proposes a Black Sea ceasefire for food exports."),
    ("SAUDI ARABIA", RED,
     "Riyadh intercepts Houthi missile",
     "A cruise missile aimed at the capital is shot down; Saudi strikes "
     "on Sanaa wound at least 15 people."),
    ("TAIWAN", BLUE,
     "KMT holds Taipei in local polls",
     "The opposition keeps Taipei and New Taipei; China sends 33 "
     "warplanes and eight warships around the island."),
    ("AUSTRALIA", AMBER,
     "Conservatives sweep Victoria",
     "Labor loses after 12 years in power; Jess Wilson is set to become "
     "the state's first elected woman premier."),
    ("MYANMAR", RED,
     "Wedding-venue strike kills ~20",
     "Witnesses say about 20 die, children among them; a school strike "
     "reported the same day kills at least 30."),
    ("KENYA", LILAC,
     "Cult leader guilty over 123 deaths",
     "Paul Mackenzie is convicted of manslaughter after telling "
     "followers to fast to death in Shakahola forest."),
    ("GULF", AMBER,
     "US disables ship in Iran blockade",
     "An aircraft strikes the Pacific Archer after warnings; it is the "
     "second such action against a blockade-runner."),
    ("MARKETS", TEAL,
     "Stocks rebound as AI fears ease",
     "The S&P 500 gains 1.6% and the Nasdaq 2.3% after the sell-off; "
     "Brent crude holds near $91 a barrel."),
]
TX, TY = 36, 304
TW, TH, TG = 466, 118, 20
for i, (tag, colour, head, body) in enumerate(stories, start=1):
    tx = TX + (i - 1) % 2 * (TW + TG)
    ty = TY + (i - 1) // 2 * (TH + 11)
    d.rounded_rectangle([tx, ty, tx + TW, ty + TH], radius=12, fill=TILE)
    d.rectangle([tx, ty + 12, tx + 5, ty + TH - 12], fill=colour)
    d.text((tx + 18, ty + 9), f"{i:02d}", font=F_NO, fill=colour)
    d.text((tx + 52, ty + 9), tag, font=F_TTAG, fill=colour)
    y = block(tx + 18, ty + 33, wrap(head, F_THEAD, TW - 36),
              F_THEAD, PAPER, 23)
    block(tx + 18, y + 3, wrap(body, F_TBODY, TW - 36),
          F_TBODY, MUTED, 20)

# ---------- also today ----------
AX, AY, AW = 36, 824, 952
d.text((AX, AY), "ALSO TODAY", font=F_ALSO_T, fill=AMBER)
items = [
    "Spain votes on Sunday in a snap election, with the right ahead in the polls.",
    "Germany passes a record €556bn budget for 2027 by 317 votes to 260.",
    "An Israeli strike kills two MSF guards outside a clinic in Gaza City.",
]
y = AY + 25
for item in items:
    d.text((AX, y), "•", font=F_ALSO, fill=AMBER)
    y = block(AX + 18, y, wrap(item, F_ALSO, AW - 18), F_ALSO, MUTED, 20)
    y += 3
d.rectangle([0, 1004, W, H], fill=(13, 22, 40))
d.text((36, 1007), "Sources: Reuters  •  BBC  •  The Guardian  •  AP",
       font=F_FOOT, fill=MUTED)

OUT = "/home/hatch/workspace/makefun/news-image-20261128/entry.png"
img.save(OUT)
print("saved", OUT, img.size)
