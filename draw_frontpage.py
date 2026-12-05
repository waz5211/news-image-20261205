#!/usr/bin/env python3
"""Draw the front page for Saturday, 5 December 2026.

One PNG, 1024x1024, drawn from scratch with PIL. No external images,
no network: every illustration is simple shapes drawn by this script.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 28)
NAVY = (26, 42, 74)
NAVY_D = (18, 30, 56)
GOLD = (214, 178, 80)
RED = (178, 34, 34)
GREY = (90, 90, 96)
LINE = (200, 192, 176)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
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


def para(draw, xy, text, fnt, width, fill, leading):
    """Draw wrapped paragraph; return y after the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(14), fill=color)
    return y + 20


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 140], fill=NAVY)
d.rectangle([0, 140, W, 144], fill=GOLD)
name = "THE WORLD TODAY"
nf = SERIF_B(58)
nw = d.textlength(name, font=nf)
d.text(((W - nw) / 2, 12), name, font=nf, fill=(250, 248, 240))
date = "Saturday, 5 December 2026"
df = SANS_B(28)
dw = d.textlength(date, font=df)
d.text(((W - dw) / 2, 88), date, font=df, fill=GOLD)

# ---------------------------------------------------------------- lead story
LX, LW = 40, 600
y = 162
y = kicker(d, LX, y, "LEAD STORY  •  UNITED STATES")
y += 4
lead_head = "Court clears firing-squad execution at Fort Hood"
y = para(d, (LX, y), lead_head, SERIF_B(37), LW, INK, 45)
y += 8
lead_body = (
    "The U.S. Supreme Court refused on Friday to halt the execution of "
    "former Army Maj. Nidal Hasan, clearing the way for him to die by "
    "firing squad at 1 p.m. today at Fort Hood, Texas — the military's "
    "first execution since 1961, and its first by firing squad since 1945."
)
y = para(d, (LX, y), lead_body, SANS(19), LW, (40, 40, 46), 25)
lead_bottom = y + 6

# lead illustration: courthouse in a navy panel
IX, IY, IW, IH = 668, 162, 316, 252
d.rectangle([IX, IY, IX + IW, IY + IH], fill=NAVY_D, outline=GOLD, width=2)
# pediment
d.polygon([(IX + 28, IY + 120), (IX + IW - 28, IY + 120),
           (IX + IW // 2, IY + 62)], fill=GOLD)
d.ellipse([IX + IW // 2 - 14, IY + 82, IX + IW // 2 + 14, IY + 110], fill=NAVY_D)
# columns
for cx in (IX + 52, IX + 122, IX + 192, IX + 262):
    d.rectangle([cx - 11, IY + 128, cx + 11, IY + 192], fill=(235, 230, 215))
    d.rectangle([cx - 16, IY + 120, cx + 16, IY + 130], fill=(235, 230, 215))
    d.rectangle([cx - 16, IY + 192, cx + 16, IY + 202], fill=(235, 230, 215))
# base + door
d.rectangle([IX + 28, IY + 202, IX + IW - 28, IY + 214], fill=(235, 230, 215))
d.rectangle([IX + IW // 2 - 22, IY + 162, IX + IW // 2 + 22, IY + 202], fill=NAVY_D)
d.text((IX + 20, IY + 222), "1 P.M. TODAY", font=SANS_B(20), fill=GOLD)

d.line([40, lead_bottom + 2, W - 40, lead_bottom + 2], fill=LINE, width=2)

# ---------------------------------------------------------------- story grid
def thumb_courthouse(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.polygon([(x + 8, y + h * 0.45), (x + w - 8, y + h * 0.45),
               (x + w // 2, y + 10)], fill=GOLD)
    for cx in (x + w * 0.22, x + w * 0.5, x + w * 0.78):
        d.rectangle([cx - 7, y + h * 0.48, cx + 7, y + h - 12], fill=(235, 230, 215))


def thumb_chart(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 26, 34))
    pts = [(x + 8, y + 22), (x + 30, y + 34), (x + 52, y + 30),
           (x + 74, y + 52), (x + 96, y + 66), (x + w - 8, y + h - 14)]
    d.line(pts, fill=(255, 90, 70), width=5, joint="curve")
    d.polygon([(x + w - 22, y + h - 26), (x + w - 6, y + h - 26),
               (x + w - 14, y + h - 8)], fill=(255, 90, 70))
    d.text((x + 10, y + h - 34), "$50k", font=SANS_B(22), fill=(255, 210, 90))


def thumb_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(36, 90, 130))
    d.polygon([(x + 22, y + 52), (x + w - 22, y + 52),
               (x + w - 34, y + 74), (x + 34, y + 74)], fill=(90, 50, 30))
    d.rectangle([x + w // 2 - 3, y + 22, x + w // 2 + 3, y + 52], fill=(220, 220, 220))
    d.polygon([(x + w // 2 + 3, y + 24), (x + w // 2 + 30, y + 50),
               (x + w // 2 + 3, y + 50)], fill=(245, 245, 240))
    for wy in (y + 82, y + 94, y + 106):
        d.arc([x + 6, wy - 8, x + w - 6, wy + 8], 0, 180, fill=(200, 225, 245), width=3)


def thumb_ship(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 78, 88))
    d.rectangle([x + 18, y + 58, x + w - 18, y + 76], fill=(30, 34, 40))
    d.rectangle([x + 42, y + 34, x + 76, y + 58], fill=(30, 34, 40))
    d.rectangle([x + 56, y + 18, x + 62, y + 34], fill=(30, 34, 40))
    d.ellipse([x + w - 34, y + 16, x + w - 12, y + 38], fill=(255, 90, 70))
    for wy in (y + 84, y + 96, y + 108):
        d.arc([x + 6, wy - 8, x + w - 6, wy + 8], 0, 180, fill=(180, 200, 215), width=3)


def thumb_chess(x, y, w, h):
    sq = w // 8
    for r in range(8):
        for c in range(8):
            col = (240, 235, 220) if (r + c) % 2 == 0 else (60, 60, 66)
            d.rectangle([x + c * sq, y + r * sq, x + (c + 1) * sq, y + (r + 1) * sq],
                        fill=col)
    # white king on a dark square, black king on a light square
    d.text((x + 3.5 * sq, y + 0.5 * sq), "K", font=SANS_B(16),
           fill=(245, 245, 240), anchor="mm")
    d.text((x + 4.5 * sq, y + 7.5 * sq), "K", font=SANS_B(16),
           fill=(30, 30, 30), anchor="mm")


def story(x, y, w, h, thumb, kicker_text, headline, body):
    tw, th = 110, 110
    thumb(x, y + 4, tw, th)
    tx = x + tw + 14
    twd = w - tw - 14
    yy = kicker(d, tx, y, kicker_text)
    yy += 2
    yy = para(d, (tx, yy), headline, SERIF_B(22), twd, INK, 27)
    yy += 3
    para(d, (tx, yy), body, SANS(16), twd, (40, 40, 46), 21)


grid_top = lead_bottom + 18
col_w = 464
row_h = 164
gap = 24
# row 1
story(40, grid_top, col_w, row_h, thumb_chart, "MARKETS  •  CRYPTO",
      "Bitcoin falls below $50,000",
      "Bitcoin slid below $50,000 for the first time since August 2024, "
      "falling about 10% in a day after warnings that AI advances threaten "
      "today's encryption.")
story(40 + col_w + gap, grid_top, col_w, row_h, thumb_courthouse,
      "UNITED STATES  •  POLITICS",
      "Bolton jailed for six months",
      "Former national security adviser John Bolton was sentenced to six "
      "months in prison for mishandling classified information, plus a "
      "$2.25 million fine.")
# row 2
y2 = grid_top + row_h + 14
story(40, y2, col_w, row_h, thumb_boat, "AFRICA  •  MIGRATION",
      "23 migrants die as boat sinks off Tunisia",
      "At least 23 African migrants, including four children, died after "
      "their boat sank off Tunisia. Fifteen people were rescued.")
story(40 + col_w + gap, y2, col_w, row_h, thumb_ship, "MIDDLE EAST  •  SECURITY",
      "U.S. destroys second Iranian mine boat",
      "U.S. forces destroyed a second Iranian boat designed to lay naval "
      "mines in the Strait of Hormuz, amid tensions over shipping.")
# row 3: chess, full width
y3 = y2 + row_h + 14
d.line([40, y3 - 8, W - 40, y3 - 8], fill=LINE, width=2)
story(40, y3, 952, row_h, thumb_chess, "SPORT  •  CHESS",
      "Gukesh and Sindarov draw Game 9; Sindarov still leads",
      "World champion Gukesh and challenger Javokhir Sindarov drew Game 9 "
      "of the World Chess Championship in 41 moves. Sindarov keeps the "
      "lead as the match heads into its final stretch.")

# ---------------------------------------------------------------- footer
fy = y3 + 132
d.line([40, fy, W - 40, fy], fill=LINE, width=2)
foot = ("All stories as reported on Saturday, 5 December 2026  •  "
        "Sources: AP, Reuters, BBC, Wall Street Journal")
d.text(((W - d.textlength(foot, font=SANS(15))) / 2, fy + 8),
       foot, font=SANS(15), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
