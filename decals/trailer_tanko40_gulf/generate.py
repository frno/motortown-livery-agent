"""Generates "GULF RACING" for Trailer_Tanko40 -> trailer_tanko40_gulf.json

Matching tanker for ../golima_semi_gulf (the Gulf Oil livery from Ford GT40 / Porsche 917K in "Le Mans"):
  - Gulf-blue base paint, orange band with navy edge lines and the same slanted leading edge as the tractor unit.
  - Large Gulf disc (orange circle with navy ring) in the middle of the tank, both sides.
  - Gulf disc on both end caps.
  - Orange center stripe on top between the catwalk grates.

Coordinates (measured, see ../reference/Trailer_Tanko40/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Flat tank zone x -560..+600, y 160..380.
  The "scm" cabinet at the front sits at x -540..-410, y 145..250. Good band: y≈200-340.
  End caps: circle r≈123 about y≈270. End layers within ±90, and before the side layers.
  Top: center stripe x ±50 is paintable.
"""
import json
import math
import os

NAME = "trailer_tanko40_gulf"
VEHICLE = "Trailer_Tanko40"

GULF_BLUE = (142, 195, 230)              # base paint #8EC3E6
ORANGE = (242, 101, 34)                  # #F26522
NAVY = (19, 41, 75)                      # #13294B
WHITE = (245, 246, 242)

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"

LEFT, RIGHT, FRONT, BACK = 90, 270, 180, 0
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 246.0


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


def disc(x, y, d, color, yaw=LEFT, flags=MIRROR):
    add(CIRCLE, x, y, yaw, scale=d / 230.0, color=color, flags=flags)


Y0 = 310
SLOPE = 0.6
NORM = math.hypot(1.0, SLOPE)


def dx(c, y):
    return c + SLOPE * (Y0 - y)


def diag(c, ytop, ybot, thick, color):
    xa, xb = dx(c, ytop), dx(c, ybot)
    length = math.hypot(xb - xa, ybot - ytop)
    ang = math.degrees(math.atan2(ybot - ytop, xb - xa))
    ox, oy = thick / 2 / NORM, thick / 2 * SLOPE / NORM
    s = thick / 115.0
    add(RECT, (xa + xb) / 2 + ox, (ytop + ybot) / 2 + oy, LEFT, roll=ang, scale=s,
        stretch=length / (230.0 * s), color=color, flags=MIRROR)


# ---------------------------------------------------------------- 1) END CAPS (±85, before the sides)
CY = 270
for yaw in (FRONT, BACK):
    disc(0, CY, 170, NAVY, yaw=yaw, flags=12)
    disc(0, CY, 146, ORANGE, yaw=yaw, flags=12)

# ---------------------------------------------------------------- 2) SIDE BAND
# Above the "scm" cabinet (top y≈250) so the band is not bent over the box (v1: 226..310 crossed the cabinet).
NB = (256, 340)                          # navy outer edge
OR = (262, 334)                          # orange
REAR = 640                               # around the rounded rear end
C_N = -500                               # slanted leading edge in the flat zone (v1: -555 ended up on the curvature)
C_O = C_N + 6 * NORM

band(dx(C_N, NB[0]), REAR, NB[0], NB[1], NAVY)
diag(C_N, NB[1], NB[0], 45, NAVY)
band(dx(C_O, OR[0]), REAR, OR[0], OR[1], ORANGE)
diag(C_O, OR[1], OR[0], 36, ORANGE)
# Covers the top end of the slanted stripes. Starts 4 cm above the edge: with +0.5 (v2) it ate the
# navy upper edge at the front of the tank.
band(C_N - 30, C_N + 90, NB[1] + 4, NB[1] + 30, GULF_BLUE)

# ---------------------------------------------------------------- 3) THE GULF DISC IN THE MIDDLE OF THE TANK
GX, GY = 40, 292
disc(GX, GY, 176, NAVY)
disc(GX, GY, 150, ORANGE)

# ---------------------------------------------------------------- 4) TOP STRIPE (between the grates)
# Kept within -560..+600 (v1 went all the way out and painted a stripe over the rear end cap).
TY0, TY1 = -560, 600
s = (TY1 - TY0) / 115.0
add(RECT, 0, (TY0 + TY1) / 2, 0, scale=s, stretch=40 / (230.0 * s), color=NAVY, pitch=270)
add(RECT, 0, (TY0 + TY1) / 2, 0, scale=s, stretch=28 / (230.0 * s), color=ORANGE, pitch=270)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
