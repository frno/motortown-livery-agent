"""Generates "FREEDOM 250" revision 3 (toned down) for Trailer_Tanko40 -> trailer_tanko40_freedom250_v3.json

Feedback on v2: the tanker drew too much attention away from the tractor unit.
v3 keeps only the "signature" from ../golima_semi_freedom250 (v2):
  - Same palette (white base paint, red #D22430, blue #141ECD) and same slant angle (SLOPE 0.6).
  - One thin red-over-blue pinstripe pair along the tank's "beltline" (y≈270, widest point),
    instead of the wide four-part stripe package.
  - A short, narrow "lightning" slash at the front: a small echo of the front of the tractor unit.
  - Small "250" in blue at the rear, below the pinstripe.
Large white surfaces mean the tractor unit is still the eye-catcher.

Coordinates (measured, see ../reference/Trailer_Tanko40/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Flat tank zone x -560..+600, y 160..380.
  The "scm" cabinet at the front: x -540..-410, y 145..250. The pipe at the rear shadows y < 165 for x > +100.
  flags 14 mirrors to the right side with the front still at the front.
"""
import json
import math
import os

NAME = "trailer_tanko40_freedom250_v3"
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


BAND_W = 246.0   # long, flat bands end up ≈6-7 % longer than 230·scale·stretch (measured in Golima v2)


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    """Horizontal band x0..x1, y0..y1 (cm)."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


SLOPE = 0.6                              # same angle as on the tractor unit
NORM = math.hypot(1.0, SLOPE)


def slash(c, ytop, ybot, thick, color):
    """Slanted stripe with its leading edge along the line x = c + SLOPE*(ytop - y), `thick` cm wide."""
    xa, xb = c, c + SLOPE * (ytop - ybot)
    length = math.hypot(xb - xa, ybot - ytop)
    ang = math.degrees(math.atan2(ybot - ytop, xb - xa))
    ox, oy = thick / 2 / NORM, thick / 2 * SLOPE / NORM
    s = thick / 115.0
    add(RECT, (xa + xb) / 2 + ox, (ytop + ybot) / 2 + oy, LEFT, roll=ang, scale=s,
        stretch=length / (230.0 * s), color=color, flags=MIRROR)


# ---------------------------------------------------------------- 1) PINSTRIPE PAIR
# Red over blue, like the order at the top of the stripe package on the tractor unit. Centered on y≈270.
RED_Y = (273.0, 280.0)
BLUE_Y = (260.0, 267.0)
X_FRONT = -470                           # the stripe starts behind the lightning slash
X_REAR = 570                             # ends before the rounded rear end
band(X_FRONT, X_REAR, *RED_Y, RED)
band(X_FRONT + 14, X_REAR, *BLUE_Y, BLUE)    # offset along the slant angle

# ---------------------------------------------------------------- 2) "LIGHTNING" ECHO AT THE FRONT
# Two short, narrow slashes (red, then blue) that the pinstripe "springs out from".
C = -528                                 # leading edge of the red slash at the top
# The bottom end is kept above the "scm" cabinet (top y≈250); v3 render 1 went down into the logo.
slash(C, RED_Y[1] + 22, 253, 7, RED)
slash(C + 16, RED_Y[1] + 10, 255, 5, BLUE)

# ---------------------------------------------------------------- 3) SMALL "250" AT THE REAR
H = 32                                   # digit height in cm (digit bbox ≈0.53 of 230·scale)
S = H / (0.53 * 230)
STEP = 27                                # distance between digit centers
CL = -480                                # center, distance forward (negative = rearward)
YD = 228                                 # 212..244: below the pinstripe, above the pipe (y<165)
for i, d in enumerate("250"):
    du = (i - 1) * STEP                  # reading direction = viewer-right (+x) on both sides
    add(DIGIT[d], -CL + du, YD, LEFT, scale=S, color=BLUE)     # left side: x = -forward
    add(DIGIT[d], CL + du, YD, RIGHT, scale=S, color=BLUE)     # right side: x = +forward

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
