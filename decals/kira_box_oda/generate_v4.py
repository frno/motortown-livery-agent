"""Oda grocery-delivery livery for Kira_Box, revision 4 -> kira_box_oda_v4.json

Why v4 (user feedback on v3, Dec. 2026): the "oda" on the BACK should be big and centred across both rear
doors, like the real truck. Only the back wordmark changes; sides are identical to v3 (text below is v3's).
Back wordmark: x-height 50 cm, rendered width ~3.61 x D (measured on the v1 side render: D 46 -> 166 cm)
= ~180 cm -> x -90..+90 on the doors (x +-110). Vertical span y 180..255 (ring 180..230, d ascender to 255)
sits between the hinge brackets (y ~132 and ~288). The door split bars (x ~ -13..+13) are drawn over the
middle of the "d"; that is built-in geometry and cannot be painted.

--- v3 notes ---
Oda grocery-delivery livery for Kira_Box, revision 3 -> kira_box_oda_v3.json

Why v3 (user feedback on v2, Dec. 2026): remove the lavender parcel, remove the upper fruit, and use fruit
that is easy to build from the available shapes instead of matching the real truck's figs exactly.
v3 keeps the v2 trim and wordmarks and replaces the figs/parcel with:
  * a green APPLE (lower front of the box): two overlapping discs, stem, leaf, highlight and a long
    shadow (6 layers)
  * a CHERRY PAIR (upper front, replaces the upper fig): two discs, two thin stems joined at the top,
    a leaf (5 layers)
  * a STRAWBERRY (box rear, where the parcel was): GeomShape_01_025-heart at roll 0 (lobes up, point
    down) with a green 5-point star as calyx (2 layers)
Shape sizes (thumb bboxes): circle 0.953, heart 0.96 w x 0.87 h, ellipse 0.96 w x 0.66 h, star 0.96 of
230*scale. Rendered shapes come out ~1.1x nominal (SKILL.md), so the layout keeps ~10 % margin.

Coordinates (decals/reference/Kira_Box/COORDINATES.md, measured Dec. 2026):
  * Left side (yaw 90): x = -forward. Box side x -115..+298, y 91..330. Box art stays within x -100..+290.
  * Right side (yaw 270): x = +forward. Fruit is mirrored with flags 14; the wordmark is written per side.
  * Back (yaw 0): rear doors; the wordmark sits on the right door (clear of the split and hinges).
Layer order: fruit -> trim (keeps the bottom trim clean of the apple shadow) -> wordmarks -> back.
"""
import json, math, os

NAME = "kira_box_oda_v4"
VEHICLE = "Kira_Box"

# palette
BASE = "#F39A2B"            # base paint (243, 154, 43) oda orange
WHITE = (250, 250, 246)
DARK = (34, 34, 38)         # cab door stripe
SHADOW = (205, 104, 22)     # long fruit shadow (darker orange)
APPLE = (128, 196, 62)      # green apple
APPLE_HI = (214, 240, 170)  # apple highlight
LEAF = (36, 112, 48)        # leaves, strawberry calyx
STEM = (92, 52, 26)         # stems, brown
CHERRY = (176, 18, 44)      # cherries, deep red
STRAW = (226, 42, 56)       # strawberry red

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"   # bbox 0.953 of 230*scale
RING = "GeomShape_01_007-ring"       # bbox 0.969 of 230*scale, stroke 23/124 of the diameter
ELLIPSE = "GeomShape_01_008-ellipse" # bbox 0.96 wide x 0.66 high of 230*scale
HEART = "GeomShape_01_025-heart"     # lobes up at roll 0; bbox 0.96 wide x 0.87 high of 230*scale
STAR5 = "GeomShape_01_009-star"      # 5-point star, point up at roll 0; bbox 0.96 of 230*scale

layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 1)),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def box(pitch, yaw, cx, cy, w, h, color, flags=12, roll=0):
    """Rectangle w (viewer-x) * h (viewer-y) in cm."""
    s = h / 115.0
    add(RECT, cx, cy, pitch, yaw, roll=roll, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


def sidebox(X0, X1, y0, y1, color):
    """Left-side box X0..X1 (left x), mirrored to the right side (flags 14)."""
    box(0, 90, (X0 + X1) / 2, (y0 + y1) / 2, X1 - X0, y1 - y0, color, flags=14)


def disc(X, y, d, color):
    """Circle of diameter d on both sides (flags 14)."""
    add(CIRCLE, X, y, 0, 90, scale=d / (0.953 * 230), color=color, flags=14)


def oval(X, y, w, roll, color):
    """Ellipse w cm long (height 0.69 w) on both sides, long axis at angle roll (deg)."""
    add(ELLIPSE, X, y, 0, 90, roll=roll, scale=w / (0.96 * 230), color=color, flags=14)


def bar(x0, y0, x1, y1, t, color):
    """Thin bar from (x0, y0) to (x1, y1), thickness t (cm), both sides (flags 14)."""
    L = math.hypot(x1 - x0, y1 - y0)
    s = t / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, 0, 90, roll=math.degrees(math.atan2(y1 - y0, x1 - x0)),
        scale=s, stretch=L / (230.0 * s), color=color, flags=14)



def apple(X, y, r):
    """Green apple (6 layers): shadow, two overlapping discs (dip at top/bottom), stem, leaf, highlight."""
    disc(X + 0.45 * r, y - 0.45 * r, 2.1 * r, SHADOW)
    disc(X - 0.32 * r, y, 1.8 * r, APPLE)
    disc(X + 0.32 * r, y, 1.8 * r, APPLE)
    bar(X - 0.05 * r, y + 0.7 * r, X + 0.12 * r, y + 1.35 * r, 0.16 * r, STEM)
    oval(X + 0.45 * r, y + 1.15 * r, 0.75 * r, 25, LEAF)
    oval(X - 0.62 * r, y + 0.35 * r, 0.5 * r, 115, APPLE_HI)


def cherries(Xj, yj, c1, c2, d):
    """Cherry pair (5 layers): stems from the joint (Xj, yj) to each cherry, a leaf at the joint, 2 discs."""
    for (cx, cy) in (c1, c2):
        bar(Xj, yj, cx, cy + 0.4 * d, 3.5, STEM)
    oval(Xj + 13, yj + 3, 26, -20, LEAF)
    for (cx, cy) in (c1, c2):
        disc(cx, cy, d, CHERRY)


def strawberry(X, y, h, st=0.78):
    """Strawberry (2 layers): heart at roll 0 (lobes up = shoulders, point down), narrowed with stretch st
    so it reads as a berry rather than a heart (first v3 render at stretch 1 read as a heart), + green
    5-point calyx on the shoulders. h = height in cm."""
    s = h / (0.87 * 230)
    add(HEART, X, y, 0, 90, scale=s, stretch=st, color=STRAW, flags=14)
    add(STAR5, X, y + 0.42 * h, 0, 90, scale=0.55 * 0.96 * 230 * s * st / (0.96 * 230), color=LEAF, flags=14)


def oda(yaw, Xc, yc, D, pitch=0):
    """White 'oda' wordmark centred at (Xc, yc = x-height middle), x-height/ring diameter D (cm)."""
    t = 0.185 * D                       # stroke
    g = 0.24 * D                        # letter gap
    step = D + g
    base = yc - D / 2
    for i in range(3):
        add(RING, Xc + (i - 1) * step, yc, pitch, yaw, scale=D / (0.969 * 230), color=WHITE)
    sx = Xc + D / 2 - t / 2             # d: tall stem (ascender 1.5*D) on the middle ring's right edge
    box(pitch, yaw, sx, base + 0.75 * D, t, 1.5 * D, WHITE)
    box(pitch, yaw, sx + step, base + D / 2, t, D, WHITE)   # a: x-height stem on the last ring


# ---- 1) SIDES: fruit ------------------------------------------------------------------------------------
# apple on the lower front of the box: body span ~ X +-1.22 r (x1.1 rendered) -> x ~ -100..+8
apple(-46, 160, 40)
# cherry pair on the upper front (replaces the v2 upper fig); joint just under the roof edge (y 330)
cherries(-42, 304, (-72, 254), (-24, 244), 32)   # leaf top ~y 318 (roof edge 330)
# strawberry on the box rear (replaces the lavender parcel): 60 cm tall, ~50 cm wide -> x ~ 226..280
strawberry(253, 186, 60)

# ---- 2) SIDES: trim (after the fruit so the apple shadow does not cover the bottom trim) -------------------
sidebox(-100, 298, 91, 101, WHITE)         # white bottom trim along the box
sidebox(-268, -118, 90, 101, DARK)         # dark stripe along the cab door bottom (above the wheel arch)

# ---- 3) WORDMARKS (separate per side so they read left-to-right), unchanged from v2 ---------------------
oda(90, 108, 228, 50)
oda(270, -108, 228, 50)

# ---- 4) BACK: big wordmark centred across both rear doors ------------------------------------------------
oda(0, 0, 205, 50)   # v4: big and centred across both doors (v3: x-height 20 on the right door)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
