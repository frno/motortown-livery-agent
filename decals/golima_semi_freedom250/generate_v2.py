"""Generates "FREEDOM 250" v2 for Golima_Semi -> golima_semi_freedom250_v2.json

Revision 2 of generate.py (v1 is kept untouched). Changes after comparing with the reference images
(agent-ref/Peterbilt Freedom  250):
  - Stripe thicknesses in the same proportions as in the profile image: red 8, blue 8, red 14, blue 11 cm (v1: 6/6/16/17).
  - The front is a "lightning bolt" like the original: a red slanted line all the way down to the bottom stripe, a blue wedge
    that ties the thin and the bottom blue stripes together, and the thick red stripe ends in a slanted point
    with a white outline inside the wedge.
  - White clean-up layers: no blue on the fender, no red spike on the hood top.
  - The stars are removed (not on the original). Turn them back on with STARS = True.
  - "250" is placed vertically at the back of the sleeper, clear of the door (left) and window (right), just as the original
    has "FREEDOM 250" vertically. The Peterbilt oval is off (OVAL = False): the game's "ZHC" badge sits there.

Coordinates (measured, see ../reference/Golima_Semi/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Hood x≈-600..-470, cab -420..-310,
         sleeper -300..-150. The hood top is at y≈213-224 (a band there colors the whole top).
  flags 14 mirrors to the right side with the front still in front.

Technique for slanted edges: a horizontal band + a slanted stripe (rotated rectangle) where the slanted line
is the leading edge. The top end of the rotated stripe sticks up a little behind the line; it is covered by the layers
drawn afterwards (later layers are on top).
"""
import json
import math
import os

NAME = "golima_semi_freedom250_v2"
VEHICLE = "Golima_Semi"
STARS = False

WHITE = (245, 246, 242)
RED = (210, 36, 48)                      # measured on the reference ≈ (210,40,50)
BLUE = (20, 30, 205)                     # measured on the reference ≈ (10,20,205)

RECT = "GeomShape_01_002-rectangle"
ELLIPSE = "GeomShape_01_008-ellipse"     # width 230·scale, height ≈0.63 of the width
STAR = "GeomShape_01_009-star"
DIGIT = {"2": "Numbers_01_025-number_2", "5": "Numbers_01_058-number_5", "0": "Numbers_01_001-zero"}

LEFT, RIGHT = 90, 270
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 246.0   # measured in v2 renders: long, flat bands end up ≈6-7 % longer than 230·scale·stretch


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    """Horizontal band x0..x1, y0..y1 (cm). Rectangle ≈239×115 per scale for flat bands."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


# ---------------------------------------------------------------- slanted lines
Y0 = 207                                 # reference height for the slanted lines
SLOPE = 0.6                              # cm backward per cm down (the original ≈0.9; our hood is shorter)
NORM = math.hypot(1.0, SLOPE)            # perpendicular width t gives horizontal width t·NORM


def dx(c, y):
    """x on the slanted line that passes through (c, Y0)."""
    return c + SLOPE * (Y0 - y)


def diag(c, ytop, ybot, thick, color):
    """Slanted stripe with its leading edge along the slanted line c from ytop down to ybot, `thick` cm wide
    (perpendicular), lying behind the line. The top end sticks up ≈0.51·thick cm behind the line."""
    xa, xb = dx(c, ytop), dx(c, ybot)
    length = math.hypot(xb - xa, ybot - ytop)
    ang = math.degrees(math.atan2(ybot - ytop, xb - xa))
    ox, oy = thick / 2 / NORM, thick / 2 * SLOPE / NORM          # half width perpendicular (backward/up)
    s = thick / 115.0
    add(RECT, (xa + xb) / 2 + ox, (ytop + ybot) / 2 + oy, LEFT, roll=ang, scale=s,
        stretch=length / (230.0 * s), color=color, flags=MIRROR)


# Stripe heights (from the top). Proportions measured on the profile image: 5:4:5:4:8:4:6 px (stripe:gap:...).
# The package is kept above y≈145: the fender top reaches y≈144, and a band there colors the fender top (v1).
R1 = (199, 207)                          # thin red
B1 = (184, 192)                          # thin blue
R2 = (163, 177)                          # thick red
B2 = (145, 156)                          # blue (bottom)
REAR = -148                              # slightly past the sleeper's rear edge: the stripes wrap around the corner

# Slanted lines (x at Y0). Horizontal widths: red ≈8 cm, white 5, blue wedge 26, white 5.
C_RED = -596                             # leading edge of the red slanted line
T_RED = 7                                # perpendicular width
C_BO = C_RED + T_RED * NORM + 5          # leading edge of the blue wedge
C_BI = C_BO + 26                         # trailing edge of the blue wedge (= leading edge of the white outline)
C_R2 = C_BI + 5                          # leading edge of the thick red point

# ---------------------------------------------------------------- 1) WHITE BASE (whole truck)
band(-690, 10, 20, 365, WHITE)

# ---------------------------------------------------------------- 2) BLUE BLOCK WITH SLANTED LEADING EDGE
band(dx(C_BO, B2[0]), REAR, B2[0], B1[1], BLUE)                      # B2..B1 in one panel
diag(C_BO, B1[1], B2[0], 30, BLUE)                                   # slanted leading edge = the wedge

# ---------------------------------------------------------------- 3) WHITE INNER PANEL (outline)
band(dx(C_BI, B2[1]), REAR, B2[1], B1[0], WHITE)
diag(C_BI, B1[0], B2[1], 20, WHITE)
band(dx(C_BO, B1[0]), REAR, B1[0], B1[1], BLUE)                      # thin blue back in (covers the white spike)

# ---------------------------------------------------------------- 4) THICK RED WITH SLANTED POINT
band(dx(C_R2, R2[0]), REAR, R2[0], R2[1], RED)
diag(C_R2, R2[1], R2[0], 9, RED)
band(dx(C_BI, R2[1]) + 1, REAR, R2[1], B1[0], WHITE)                 # white gap above (covers the red spike)

# ---------------------------------------------------------------- 5) TOP RED + SLANTED LINE
band(-605, REAR, B1[1], R1[0], WHITE)                                # white gap (covers the blue spike)
band(C_RED, REAR, R1[0], R1[1], RED)
diag(C_RED, R1[1], B2[0], T_RED, RED)

# ---------------------------------------------------------------- 6) CLEAN-UP (white on white)
# The fender: no blue/red patch. An almost square panel (stretch≈1.3, -665..-440 × 60..145)
# covered up to y≈157 in the first render and erased the bottom blue stripe on the hood. A flat
# band (stretch ≫ 1) keeps the height; the fender top is at y≈100..144.
band(-665, -440, 100, 140, WHITE)
band(-625, -465, R1[1] + 0.5, 226, WHITE)                            # hood top: no red spike

# ---------------------------------------------------------------- 7) BADGE in the wedge
# The game's built-in "ZHC" badge (x≈-555..-530, y 160..180) is drawn on top of decals and ends up in the middle of
# the blue wedge, exactly where the Peterbilt oval sits on the original. A separate oval (tried in a v2 render)
# collided with the badge, so it was dropped. Set OVAL = True to try again.
OVAL = False
if OVAL:
    OY = (R2[1] + B1[0]) / 2
    OX = dx(C_BO, OY) + 13
    add(ELLIPSE, OX, OY, LEFT, scale=17 / 230, color=WHITE, flags=MIRROR)
    add(ELLIPSE, OX, OY, LEFT, scale=14 / 230, color=RED, flags=MIRROR)

if STARS:
    for x in (-283, -248, -213, -178):
        add(STAR, x, sum(B2) / 2, LEFT, scale=9 / (0.92 * 230), color=WHITE, flags=MIRROR)

# ---------------------------------------------------------------- 8) "250" VERTICAL (per side)
# The front edge of the sleeper right behind the exhaust pipe (forward ≈255..298) is free on both sides:
# the door on the left side starts at forward≈247, the window on the right side is at forward≈190..241
# (measured in the v1 renders). Above the stripes (y>207) and below the sleeper roof (y<297).
H = 22                                   # digit height in cm (digit bbox ≈0.53 of 230·scale)
S = H / (0.53 * 230)
CL = 276                                 # center, distance forward
for d, y in zip("250", (284, 259, 234)):
    add(DIGIT[d], -CL, y, LEFT, scale=S, color=BLUE)     # left side: x = -forward
    add(DIGIT[d], CL, y, RIGHT, scale=S, color=BLUE)     # right side: x = +forward

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
