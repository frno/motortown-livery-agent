"""Generates the AC/DC livery for Golima_Semi -> golima_semi_acdc.json

Inspired by the AC/DC logo: angular block letters "AC", the slanted lightning bolt, and "DC".
  - Black base paint (the logo is black; here it is inverted: bone-white letters on black, red bolt shadow).
  - The game has no letters, so A, C and D are built from rectangles/triangles (white shape + black counter).
  - Left side reads (front -> back): AC on the hood, bolt on the door, DC on the sleeper.
    The right side is a separate set of layers that reads the right way round from the right:
    (viewer's left = rear) AC on the sleeper, bolt on the door, DC on the hood.
  - Red drop shadow behind each bolt, red base-line stripe along the sides, red centre stripe on top.

Coordinates (see ../reference/Golima_Semi/COORDINATES.md):
  Sides: yaw 90 = left (x = -forward), yaw 270 = right (x = +forward). Hood x -600..-470, door -420..-310,
  sleeper -300..-150. Letters stay below y 215 so they do not paint the hood top (y~224).
  Both side projections are written in the "screen frame": x increases to the viewer's right.
"""
import json
import math
import os

NAME = "golima_semi_acdc"
VEHICLE = "Golima_Semi"

BLACK = (10, 10, 12)                     # base paint #0A0A0C (also used for counters)
BONE = (244, 242, 234)                   # #F4F2EA
RED = (214, 24, 32)                      # #D61820

RECT = "GeomShape_01_002-rectangle"
TRI = "GeomShape_01_012-triangle"        # apex up; bbox ~0.96 wide x 0.83 high of 230*scale, centred

LEFT, RIGHT = 90, 270
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=BONE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def rect(x, y, w, h, color, yaw, roll=0, flags=12):
    s = h / 115.0
    add(RECT, x, y, yaw, roll=roll, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


def tri(x, y, w, h, color, yaw, roll=0, flags=12):
    """Triangle with bbox w x h (before rotation), centre x,y."""
    s = h / (0.83 * 230.0)
    add(TRI, x, y, yaw, roll=roll, scale=s, stretch=w / (0.96 * 230.0 * s), color=color, flags=flags)


# ---------------------------------------------------------------- letters (centre cx, bottom y0)
LH = 66.0     # letter height
LW = 54.0     # letter width
T = 17.0      # stroke


def letter_A(cx, y0, yaw):
    cy = y0 + LH / 2
    tri(cx, cy, LW + 6, LH, BONE, yaw)
    tri(cx, y0 + LH * 0.27 - 1, LW * 0.36, LH * 0.52, BLACK, yaw)         # counter / bottom notch
    rect(cx, y0 + LH * 0.42, LW * 0.34, 7, BONE, yaw)                      # crossbar


def letter_C(cx, y0, yaw):
    cy = y0 + LH / 2
    rect(cx, cy, LW, LH, BONE, yaw)
    rect(cx + T / 2 + 2, cy, LW - T + 4, LH - 2 * T, BLACK, yaw)           # opening to the right


def letter_D(cx, y0, yaw):
    cy = y0 + LH / 2
    rect(cx, cy, LW, LH, BONE, yaw)
    rect(cx + 1, cy, LW - 2 * T + 2, LH - 2 * T, BLACK, yaw)               # counter


GLYPH = {"A": letter_A, "C": letter_C, "D": letter_D}


# ---------------------------------------------------------------- bolt (unit box, u right, v up, height 1)
def bolt(cx, y0, H, color, yaw, dx=0.0, dy=0.0):
    """AC/DC style bolt: a slanted bar on top and a triangle pointing down-left. Box bottom-centre cx, y0."""
    def P(u, v):
        return cx + (u - 0.4) * H + dx, y0 + v * H + dy
    # upper bar from (0.62,1.0) to (0.30,0.46)
    (ax, ay), (bx, by) = P(0.64, 1.0), P(0.28, 0.44)
    length = math.hypot(bx - ax, by - ay)
    ang = math.degrees(math.atan2(ay - by, ax - bx))
    rect((ax + bx) / 2, (ay + by) / 2, length, 0.30 * H, color, yaw, roll=ang)
    # lower triangle: base centre (0.40,0.55), apex (0.02,0.0)
    (tx, ty), (px, py) = P(0.42, 0.56), P(0.02, 0.0)
    th = math.hypot(tx - px, ty - py)
    dirang = math.degrees(math.atan2(py - ty, px - tx))        # direction base -> apex
    tri((tx + px) / 2, (ty + py) / 2, 0.52 * H, th, color, yaw, roll=dirang - 90)


BOLT_H = 92.0
BOLT_Y0 = 130.0
Y0 = 140.0

# ---------------------------------------------------------------- 1) red base line along both sides
rect(-385, 126, 470, 8, RED, LEFT, flags=14)          # x -620..-150, mirrored to the right side

# ---------------------------------------------------------------- 2) LEFT side: AC (hood) bolt (door) DC (sleeper)
for ch, cx in (("A", -566), ("C", -506)):
    GLYPH[ch](cx, Y0, LEFT)
bolt(-366, BOLT_Y0, BOLT_H, RED, LEFT, dx=4, dy=-4)
bolt(-366, BOLT_Y0, BOLT_H, BONE, LEFT)
for ch, cx in (("D", -262), ("C", -198)):
    GLYPH[ch](cx, Y0, LEFT)

# ---------------------------------------------------------------- 3) RIGHT side: reads AC (sleeper) bolt DC (hood)
for ch, cx in (("A", 198), ("C", 262)):
    GLYPH[ch](cx, Y0, RIGHT)
bolt(366, BOLT_Y0, BOLT_H, RED, RIGHT, dx=4, dy=-4)
bolt(366, BOLT_Y0, BOLT_H, BONE, RIGHT)
for ch, cx in (("D", 506), ("C", 566)):
    GLYPH[ch](cx, Y0, RIGHT)

# ---------------------------------------------------------------- 4) top: red centre stripe (hood, cab, sleeper)
TOP = 270
for (y0, y1) in ((-605, -445), (-425, -305), (-300, -150)):
    s = (y1 - y0) / 115.0
    add(RECT, 0, (y0 + y1) / 2, 0, scale=s, stretch=26 / (230.0 * s), color=RED, pitch=TOP)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
