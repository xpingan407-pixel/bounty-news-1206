from PIL import Image, ImageDraw, ImageFont
import math

S = 2  # supersample
W = 1024 * S

BG_TOP = (10, 16, 30)
BG_BOT = (17, 26, 46)
CARD = (23, 33, 56)
CARD_EDGE = (44, 58, 89)
GOLD = (232, 180, 74)
RED = (226, 87, 76)
TEAL = (79, 209, 197)
WHITE = (245, 247, 250)
GREY = (150, 163, 184)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FC = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
FCR = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf"


def f(path, size):
    return ImageFont.truetype(path, int(size * S))


img = Image.new("RGB", (W, W), BG_TOP)
d = ImageDraw.Draw(img)
for y in range(W):
    t = y / W
    d.line([(0, y), (W, y)], fill=tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3)))


def tw(txt, font):
    b = d.textbbox((0, 0), txt, font=font)
    return b[2] - b[0]


def spaced(draw, xy, txt, font, fill, tracking=0):
    x, y = xy
    for ch in txt:
        draw.text((x, y), ch, font=font, fill=fill)
        x += tw(ch, font) + tracking * S


# ---------------- header ----------------
pad = 56 * S
d.text((pad, 52 * S), "SUNDAY", font=f(FC, 26), fill=GOLD)
top = "WORLD NEWS IN ONE IMAGE"
d.text((pad + tw("SUNDAY", f(FC, 26)) + 18 * S, 52 * S), top, font=f(FC, 26), fill=GREY)
d.text((pad - 3 * S, 88 * S), "6 December 2026", font=f(FB, 88), fill=WHITE)
sub = "Six stories that shaped the day, from the Gulf to Berlin"
d.text((pad, 196 * S), sub, font=f(FCR, 30), fill=GREY)
d.line([(pad, 236 * S), (W - pad, 236 * S)], fill=CARD_EDGE, width=2 * S)


# ---------------- icons ----------------
def icon_tanker(dr, cx, cy, r):
    dr.polygon([(cx - r, cy + r * 0.45), (cx + r, cy + r * 0.45), (cx + r * 0.72, cy + r * 0.95),
                (cx - r * 0.72, cy + r * 0.95)], outline=GOLD, width=3 * S)
    dr.rectangle([cx - r * 0.62, cy - r * 0.02, cx + r * 0.35, cy + r * 0.42], outline=GOLD, width=3 * S)
    dr.line([(cx - r * 0.62, cy + r * 0.2), (cx + r * 0.35, cy + r * 0.2)], fill=GOLD, width=3 * S)
    dr.rectangle([cx - r * 0.1, cy - r * 0.35, cx + r * 0.3, cy + r * 0.0], outline=GOLD, width=3 * S)
    # burst
    bx, by = cx + r * 0.62, cy - r * 0.55
    for a in range(0, 360, 45):
        rad = math.radians(a)
        dr.line([(bx + math.cos(rad) * r * 0.12, by + math.sin(rad) * r * 0.12),
                 (bx + math.cos(rad) * r * 0.34, by + math.sin(rad) * r * 0.34)], fill=RED, width=3 * S)


def icon_mine(dr, cx, cy, r):
    dr.polygon([(cx - r, cy + r * 0.9), (cx - r * 0.15, cy - r * 0.15), (cx + r * 0.3, cy + r * 0.9)],
               outline=GREY, width=3 * S)
    dr.polygon([(cx - r * 0.05, cy + r * 0.9), (cx + r * 0.5, cy + r * 0.1), (cx + r, cy + r * 0.9)],
               outline=GREY, width=3 * S)
    # derrick
    dr.line([(cx - r * 0.2, cy + r * 0.9), (cx + r * 0.12, cy - r * 0.75)], fill=GOLD, width=3 * S)
    dr.line([(cx + r * 0.5, cy + r * 0.9), (cx + r * 0.12, cy - r * 0.75)], fill=GOLD, width=3 * S)
    dr.line([(cx - r * 0.05, cy + r * 0.35), (cx + r * 0.36, cy + r * 0.35)], fill=GOLD, width=3 * S)
    dr.line([(cx + r * 0.02, cy + r * 0.0), (cx + r * 0.28, cy + r * 0.0)], fill=GOLD, width=3 * S)
    bx, by = cx - r * 0.55, cy - r * 0.5
    for a in range(0, 360, 60):
        rad = math.radians(a)
        dr.line([(bx + math.cos(rad) * r * 0.1, by + math.sin(rad) * r * 0.1),
                 (bx + math.cos(rad) * r * 0.28, by + math.sin(rad) * r * 0.28)], fill=RED, width=3 * S)


def icon_courthouse(dr, cx, cy, r):
    dr.polygon([(cx - r, cy - r * 0.05), (cx, cy - r * 0.75), (cx + r, cy - r * 0.05)], outline=GOLD, width=3 * S)
    dr.line([(cx - r, cy + r * 0.05), (cx + r, cy + r * 0.05)], fill=GOLD, width=3 * S)
    for i in range(4):
        x = cx - r * 0.72 + i * r * 0.48
        dr.line([(x, cy + r * 0.18), (x, cy + r * 0.62)], fill=GOLD, width=3 * S)
    dr.line([(cx - r, cy + r * 0.75), (cx + r, cy + r * 0.75)], fill=GOLD, width=3 * S)
    dr.line([(cx - r * 0.75, cy + r * 0.92), (cx + r * 0.75, cy + r * 0.92)], fill=GOLD, width=3 * S)


def icon_radiation(dr, cx, cy, r):
    for a0 in (-90, 30, 150):
        dr.pieslice([cx - r * 0.95, cy - r * 0.95, cx + r * 0.95, cy + r * 0.95],
                    a0, a0 + 60, fill=TEAL, outline=None)
    dr.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42], fill=BG_TOP, outline=TEAL, width=3 * S)
    dr.ellipse([cx - r * 0.12, cy - r * 0.12, cx + r * 0.12, cy + r * 0.12], fill=TEAL)


def icon_missile(dr, cx, cy, r):
    dr.polygon([(cx + r * 0.55, cy - r * 0.85), (cx + r * 0.78, cy - r * 0.2), (cx + r * 0.32, cy - r * 0.2)],
               outline=RED, width=3 * S)
    dr.line([(cx + r * 0.55, cy - r * 0.2), (cx - r * 0.3, cy + r * 0.9)], fill=RED, width=3 * S)
    dr.line([(cx + r * 0.2, cy + r * 0.15), (cx + r * 0.95, cy + r * 0.9)], fill=(90, 105, 135), width=3 * S)
    for i, off in enumerate((0.0, 0.3, 0.6)):
        y = cy + r * (0.3 + off)
        dr.arc([cx - r * 0.85 + off * r * 0.5, y - r * 0.2, cx - r * 0.35 + off * r * 0.5, y + r * 0.2], 200, 340,
               fill=(90, 105, 135), width=3 * S)


def icon_gas(dr, cx, cy, r):
    dr.rounded_rectangle([cx - r * 0.62, cy - r * 0.85, cx + r * 0.62, cy + r * 0.9], radius=r * 0.25,
                         outline=TEAL, width=3 * S)
    dr.polygon([(cx, cy - r * 0.45), (cx - r * 0.3, cy + r * 0.1), (cx - r * 0.12, cy + r * 0.42),
                (cx + r * 0.12, cy + r * 0.42), (cx + r * 0.3, cy + r * 0.1)], fill=TEAL)
    # gauge
    dr.arc([cx + r * 0.05, cy + r * 0.35, cx + r * 0.95, cy + r * 1.25], 180, 360, fill=GREY, width=3 * S)
    dr.line([(cx + r * 0.5, cy + r * 0.8), (cx + r * 0.18, cy + r * 0.72)], fill=RED, width=3 * S)


# ---------------- cards ----------------
cards = [
    ("STRAIT OF HORMUZ", "Five oil tankers explode;\na US F-16 goes down", "Shipping on alert as Iran denies a role", RED, icon_tanker),
    ("PAKISTAN", "Militants storm Barrick's\nReko Diq copper mine", "8 civilians killed, hostages freed", RED, icon_mine),
    ("UNITED STATES", "Nidal Hasan executed for\nthe Fort Hood attack", "13 soldiers killed in 2009; families speak", GOLD, icon_courthouse),
    ("ZAPORIZHZHIA", "Ceasefire holds around\nthe nuclear plant", "External power restored, IAEA confirms", TEAL, icon_radiation),
    ("SAUDI ARABIA", "Coalition strikes Houthi\ntargets; Farasan port hit", "Riyadh and the south under alert", RED, icon_missile),
    ("GERMANY", "Gas storage falls below\nhalf full for winter", "Far under the usual level for December", TEAL, icon_gas),
]

top_y = 264 * S
bottom = W - pad
cols, rows = 2, 3
gap = 22 * S
cw = (W - 2 * pad - gap) // cols
ch = (bottom - top_y - (rows - 1) * gap) // rows

fh = f(FC, 26)
fd = f(FCR, 21)
fk = f(FC, 19)

for i, (kick, head, detail, accent, icon) in enumerate(cards):
    c, r_ = i % cols, i // cols
    x = pad + c * (cw + gap)
    y = top_y + r_ * (ch + gap)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=18 * S, fill=CARD, outline=CARD_EDGE, width=2 * S)
    # accent bar
    d.rounded_rectangle([x, y + 18 * S, x + 4 * S, y + ch - 18 * S], radius=2 * S, fill=accent)
    # icon
    icx, icy = x + 50 * S, y + 50 * S
    icon(d, icx, icy, 26 * S)
    # kicker
    d.text((x + 88 * S, y + 26 * S), kick, font=fk, fill=accent)
    # headline, wrapped to the card's inner width
    maxw = cw - 88 * S - 20 * S
    lines = []
    for para in head.split("\n"):
        cur = ""
        for word in para.split(" "):
            trial = (cur + " " + word).strip()
            if d.textlength(trial, font=fh) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    d.multiline_text((x + 88 * S, y + 52 * S), "\n".join(lines), font=fh, fill=WHITE, spacing=5 * S)
    # detail
    d.multiline_text((x + 26 * S, y + ch - 40 * S), detail, font=fd, fill=GREY, spacing=4 * S)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
import os
print(os.path.getsize("entry.png"))
