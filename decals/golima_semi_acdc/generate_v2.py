"""Generates AC/DC v2 for Golima_Semi -> golima_semi_acdc_v2.json

Why v2: v1 built the letters from rectangles/triangles (30 layers) and did not look good. v2 uses the
user's technique of CROPPING WORD DECALS (6 layers per side for the letters):
  - "A": Recycling_Recycle_25 (GU-JWA) with a black square over "GU-JW", so only the final "A" shows.
  - "C": GeomShape_01_023-ring (roll 90) = a ring with an opening, reads as a "C".
  - "D": Recycling_Recycle_23 (DISTRICT) with a black square over "ISTRICT", so only the "D" shows.
  - second "C": another ring.
The black squares use the base paint colour (#0A0A0C), so they act as erasers. The relative layout is the
user's right-side JSON (yaw 270). It is scaled by K about its centre, the D group is moved GAP cm right to
make room for the lightning bolt between C and D, and the bolt (slanted bar + triangle, white with a red
shadow) is added.
On BOTH sides +x is the viewer's right (yaw 90 left, yaw 270 right), so the same layout is used on both
sides, only the centre x differs (right sleeper forward ~+225, left sleeper ~-228).
"""
import json
import math
import os

NAME = "golima_semi_acdc_v2"
VEHICLE = "Golima_Semi"

WHITE = (242, 242, 242)
BLACK = (10, 10, 12)                     # = base paint
RED = (214, 24, 32)

WORD_A = "Recycling_Recycle_25"          # GU-JWA
WORD_D = "Recycling_Recycle_23"          # DISTRICT
SQUARE = "GeomShape_01_011-square"
RING = "GeomShape_01_023-ring"
RECT = "GeomShape_01_002-rectangle"
TRI = "GeomShape_01_012-triangle"        # apex up, bbox ~0.96 x 0.83 of 230*scale

K = 0.92                                 # size factor relative to the user's original layout
GAP = 40.0                               # extra cm (before K) between the 2nd C and D for the bolt
SRC_CENTER = 240.0                       # centre of the original layout
Y = 215.0                                # height of the text row
CENTERS = {270: 232.0, 90: -226.0}       # yaw -> centre x on the sleeper

# (decalKey, x, roll, scale, stretch, colour, shifted by GAP?) - from the user's JSON
LAYOUT = [
    (WORD_A, 159.617, 0, 0.43478, 1.0, WHITE, False),      # "GU-JWA"
    (SQUARE, 148.535, 0, 0.09639, 3.65, BLACK, False),     # hides "GU-JW", leaves "A"
    (RING, 220.0, 90, 0.08765, 0.909, WHITE, False),       # "C"
    (WORD_D, 300.253, 0, 0.46784, 1.0, WHITE, True),       # "DISTRICT"
    (SQUARE, 310.565, 0, 0.09639, 3.958, BLACK, True),     # hides "ISTRICT", leaves "D"
    (RING, 269.406, 90, 0.08765, 0.909, WHITE, True),      # "C"
]
BOLT_X = 242.0                           # centre of the C-D gap in layout coordinates
BOLT_DX = {270: 0.0, 90: -9.0}           # per-side bolt nudge (measured in the renders)
BOLT_H = 42.0                            # bolt height in cm (final)

layers = []


def add(key, x, y, yaw, roll, scale, stretch, color):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 3), y=round(y, 3)),
                       rotation=dict(pitch=0, yaw=yaw, roll=round(roll, 3) % 360),
                       decalScale=round(scale, 5), stretch=round(stretch, 4), coverage=1, flags=12))


def rect(x, y, w, h, color, yaw, roll=0):
    s = h / 115.0
    add(RECT, x, y, yaw, roll, s, w / (230.0 * s), color)


def tri(x, y, w, h, color, yaw, roll=0):
    s = h / (0.83 * 230.0)
    add(TRI, x, y, yaw, roll, s, w / (0.96 * 230.0 * s), color)


def bolt(cx, y0, H, color, yaw, dx=0.0, dy=0.0):
    """AC/DC style bolt: slanted bar on top + triangle pointing down-left. Box bottom-centre cx, y0."""
    def P(u, v):
        return cx + (u - 0.4) * H + dx, y0 + v * H + dy
    (ax, ay), (bx, by) = P(0.64, 1.0), P(0.28, 0.44)
    rect((ax + bx) / 2, (ay + by) / 2, math.hypot(bx - ax, by - ay), 0.30 * H, color, yaw,
         roll=math.degrees(math.atan2(ay - by, ax - bx)))
    (tx, ty), (px, py) = P(0.42, 0.56), P(0.02, 0.0)
    th = math.hypot(tx - px, ty - py)
    tri((tx + px) / 2, (ty + py) / 2, 0.40 * H, th, color, yaw,
        roll=math.degrees(math.atan2(py - ty, px - tx)) - 90)


def side(yaw):
    c = CENTERS[yaw]

    def X(x):
        return c + (x - SRC_CENTER - GAP / 2) * K

    for key, x, roll, s, st, col, shifted in LAYOUT:
        add(key, X(x + (GAP if shifted else 0.0)), Y, yaw, roll, s * K, st, col)
    bx = X(BOLT_X + GAP / 2) + BOLT_DX[yaw]
    bolt(bx, Y - BOLT_H / 2, BOLT_H, RED, yaw, dx=3, dy=-3)       # red shadow first
    bolt(bx, Y - BOLT_H / 2, BOLT_H, WHITE, yaw)


side(270)    # right side
side(90)     # left side

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
