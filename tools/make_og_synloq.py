#!/usr/bin/env python3
"""Generate og-synloq.png (1200x630) — article-specific social preview card.

Same terminal-window style as make_og.py, but for the Synloq note:
prompt line, article title, and a writer -> relay -> reviewer mini diagram.
"""
from PIL import Image, ImageDraw, ImageFont

OUT = "og-synloq.png"
W, H = 1200, 630

BG = (6, 10, 16)
PN = (10, 18, 27)
BD = (27, 44, 59)
SEP = (18, 32, 44)
GR = (61, 255, 160)
CY = (69, 225, 255)
T2 = (168, 192, 211)
MU = (125, 147, 166)

REGULAR = "C:/Windows/Fonts/consola.ttf"
BOLD = "C:/Windows/Fonts/consolab.ttf"


def font(size, bold=False):
    path = BOLD if bold else REGULAR
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(REGULAR, size)


def wrap(text, fnt, max_w, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# terminal window
d.rounded_rectangle([70, 70, 1130, 560], radius=24, fill=PN, outline=BD, width=3)
for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
    d.ellipse([110 + i * 40, 108, 134 + i * 40, 132], fill=c)
d.line([70, 158, 1130, 158], fill=SEP, width=2)

x = 120
f29 = font(29)
f29b = font(29, bold=True)
f44b = font(44, bold=True)
f22 = font(22)

# prompt line
y = 190
w = d.textlength("omiagkov@prod:~$ ", font=f29b)
d.text((x, y), "omiagkov@prod:~$ ", font=f29b, fill=GR)
d.text((x + w, y), "cat notes/synloq-review.md", font=f29, fill=CY)

# article title, wrapped
title = "Synloq: coding-agent chats that review each other"
y += 70
for line in wrap(title, f44b, W - 2 * x, d):
    d.text((x, y), line, font=f44b, fill=T2)
    y += 58

# mini diagram: writer -> relay -> reviewer
by, bh = 420, 64
boxes = [("writer", 150), ("synloq relay", 500), ("reviewer", 850)]
bw = 200
for label, bx in boxes:
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=10, outline=BD, width=2)
    tw = d.textlength(label, font=f22)
    d.text((bx + (bw - tw) / 2, by + 20), label, font=f22, fill=CY if label == "synloq relay" else T2)


def arrow(x1, x2, label):
    d.line([x1, by + bh / 2, x2 - 10, by + bh / 2], fill=MU, width=2)
    d.polygon([(x2, by + bh / 2), (x2 - 12, by + bh / 2 - 7), (x2 - 12, by + bh / 2 + 7)], fill=MU)
    tw = d.textlength(label, font=f22)
    d.text(((x1 + x2 - tw) / 2, by - 34), label, font=f22, fill=MU)


arrow(350, 500, "findings")
arrow(700, 850, "pushback")

img.save(OUT)
print(OUT, img.size)