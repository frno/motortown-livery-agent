"""Generates "FREEDOM 250" for Trailer_Tanko40 -> trailer_tanko40_freedom250.json

Simple matching trailer for ../golima_semi_freedom250 (revision 2, generate_v2.py):
  - Same palette (white base paint, red #D22430, blue #141ECD).
  - Same stripe package red/blue/red/blue in the ratio 8/8/14/11 with 7 cm gaps, scaled ×K
    so it does not get lost on the large tank.
  - Same "lightning" front: red slanted line, blue wedge and thick red stripe with slanted tip and white outline.
  - "250" in blue at the rear of the tank, below the stripes (per side, so the number reads the right way).

Coordinates (measured, see ../reference/Trailer_Tanko40/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Flat tank zone x -560..+600, y 160..380.
  The "scm" cabinet at the front sits at x -540..-410, y 145..250: the stripe package therefore lies above y 255.
  The pipe at the rear shadows y < 165 for x > +100.
  flags 14 mirrors to the right side with the front still at the front.
"""
import json
import math
import os

NAME = "trailer_tanko40_freedom250"
VEHICLE = "Trailer_Tanko40"

WHITE = (245, 246, 242)
RED = (210, 36, 48)
BLUE = (20, 30, 205)

RECT = "GeomShape_01_002-rectangle"
DIGIT = {"2": "Numbers_01_025-number_2", "5": "Numbers_01_058-number_5", "0": "Numbers_01_001-zero"}

LEFT, RIGHT = 90, 270
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 246.0   # as in Golima v2: long, flat bands end up ≈6-7 % longer than 230·scale·stretch


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    """Horizontal band x0..x1, y0..y1 (cm)."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


# ---------------------------------------------------------------- stripe package (×K of Golima v2)
K = 1.5
BOT = 255.0                              # bottom edge, clear of the "scm" cabinet (top y≈250)
_h = [11, 7, 14, 7, 8, 7, 8]             # from the bottom: B2, gap, R2, gap, B1, gap, R1 (Golima v2, cm)
_y = [BOT]
for h in _h:
    _y.append(_y[-1] + h * K)
B2 = (_y[0], _y[1])
R2 = (_y[2], _y[3])
B1 = (_y[4], _y[5])
R1 = (_y[6], _y[7])                      # top ≈ 348, below the curvature (y≈370)
REAR = 615                               # slightly onto the rounded rear end

# ---------------------------------------------------------------- slanted lines
Y0 = R1[1]
SLOPE = 0.6                              # same angle as on the tractor unit


NORM = math.hypot(1.0, SLOPE)


def dx(c, y):
    """x on the slanted line passing through (c, Y0)."""
    return c + SLOPE * (Y0 - y)


def diag(c, ytop, ybot, thick, color):
    """Slanted stripe with its leading edge along the slanted line c from ytop down to ybot, `thick` cm wide."""
    xa, xb = dx(c, ytop), dx(c, ybot)
    length = math.hypot(xb - xa, ybot - ytop)
    ang = math.degrees(math.atan2(ybot - ytop, xb - xa))
    ox, oy = thick / 2 / NORM, thick / 2 * SLOPE / NORM
    s = thick / 115.0
    add(RECT, (xa + xb) / 2 + ox, (ytop + ybot) / 2 + oy, LEFT, roll=ang, scale=s,
        stretch=length / (230.0 * s), color=color, flags=MIRROR)


C_RED = -548                             # leading edge of the red slanted line at the top (flat zone starts at -560)
T_RED = 7 * K
C_BO = C_RED + T_RED * NORM + 5 * K      # leading edge of the blue wedge
C_BI = C_BO + 26 * K                     # trailing edge of the blue wedge
C_R2 = C_BI + 5 * K                      # leading edge of the thick red tip

# ---------------------------------------------------------------- 1) BLUE BLOCK WITH SLANTED LEADING EDGE
band(dx(C_BO, B2[0]), REAR, B2[0], B1[1], BLUE)
diag(C_BO, B1[1], B2[0], 30 * K, BLUE)

# ---------------------------------------------------------------- 2) WHITE INNER FIELD (outline)
band(dx(C_BI, B2[1]), REAR, B2[1], B1[0], WHITE)
diag(C_BI, B1[0], B2[1], 20 * K, WHITE)
band(dx(C_BO, B1[0]), REAR, B1[0], B1[1], BLUE)                      # thin blue back

# ---------------------------------------------------------------- 3) THICK RED WITH SLANTED TIP
band(dx(C_R2, R2[0]), REAR, R2[0], R2[1], RED)
diag(C_R2, R2[1], R2[0], 9 * K, RED)
band(dx(C_BI, R2[1]) + 1, REAR, R2[1], B1[0], WHITE)                 # white gap above (covers the red spike)

# ---------------------------------------------------------------- 4) TOP RED + SLANTED LINE
band(C_RED - 20, REAR, B1[1], R1[0], WHITE)                          # white gap (covers the blue spike)
band(C_RED, REAR, R1[0], R1[1], RED)
diag(C_RED, R1[1], B2[0], T_RED, RED)
# No red/blue spike over the top (r1 render: blue wedge stuck up to y≈354 at x≈-470).
band(C_RED - 15, C_RED + 110, R1[1] + 0.5, R1[1] + 22, WHITE)

# ---------------------------------------------------------------- 5) "250" AT THE REAR, BELOW THE STRIPES
# At the rear of the tank (forward -500..-340), between the pipe (y<165) and the stripes (y≥255).
H = 52                                   # digit height in cm (digit bbox ≈0.53 of 230·scale)
S = H / (0.53 * 230)
STEP = 44                                # distance between digit centers
CL = -420                                # center, distance forward (negative = rearward)
YD = 208
for i, d in enumerate("250"):
    du = (i - 1) * STEP                  # reading direction = viewer-right (+x) on both sides
    add(DIGIT[d], -CL + du, YD, LEFT, scale=S, color=BLUE)     # left side: x = -forward
    add(DIGIT[d], CL + du, YD, RIGHT, scale=S, color=BLUE)     # right side: x = +forward

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
