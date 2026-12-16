"""Generates the "FREEDOM 250" livery for Golima_Semi -> golima_semi_freedom250.json

Based on the Peterbilt 589 "Freedom 250" (agent-ref/Peterbilt Freedom  250):
  - White truck with a red/white/blue stripe package along the hood, door and sleeper.
  - The stripes from the top: thin red, thin blue, thick red, thick blue.
  - At the front of the hood the stripes drop into a diagonal "swoosh" (thin red + wide blue slanted line).
  - "250" on the sleeper, white stars in the blue band.

The whole truck is covered by decals (the first layer is a white, mirrored side panel). The base
paint therefore does not matter for the paintable surfaces.

Coordinates (measured, see ../reference/Golima_Semi/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Hood x≈-600..-470, cab -420..-310,
         sleeper -300..-150. Common band height y≈130-222 (hood top y≈224).
  flags 14 mirrors to the right side with the front still in front.
  The side panel also paints the roof, the fender fronts and the sleeper's rear wall (each side its own half).
  Text ("250") is not mirrored, but placed per side (cluster rule: left CL+du, right -CL+du).
"""
import json
import math
import os

NAME = "golima_semi_freedom250"
VEHICLE = "Golima_Semi"

WHITE = (245, 246, 242)
RED = (205, 32, 44)
BLUE = (30, 40, 185)

RECT = "GeomShape_01_002-rectangle"
STAR = "GeomShape_01_009-star"            # 5-pointed
DIGIT = {"2": "Numbers_01_025-number_2", "5": "Numbers_01_058-number_5", "0": "Numbers_01_001-zero"}

LEFT, RIGHT = 90, 270
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    """Horizontal band x0..x1, y0..y1 (cm). Rectangle ≈230×115 per scale."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


def slash(xa, ya, xb, yb, thick, color, yaw=LEFT, flags=MIRROR):
    """Slanted stroke from (xa, ya) to (xb, yb) with thickness thick (perpendicular to the stroke)."""
    length = math.hypot(xb - xa, yb - ya)
    ang = math.degrees(math.atan2(yb - ya, xb - xa))
    s = thick / 115.0
    add(RECT, (xa + xb) / 2, (ya + yb) / 2, yaw, roll=ang, scale=s, stretch=length / (230.0 * s),
        color=color, flags=flags)


# ---------------------------------------------------------------- 1) WHITE BASE (whole truck)
# One mirrored side panel covers both sides, the hood/roof halves, the fender fronts and
# the sleeper's rear wall. x=0 includes the rear fender pieces (x≈-60..-20).
band(-690, 10, 20, 365, WHITE)

# ---------------------------------------------------------------- 2) STRIPE PACKAGE (mirrored)
REAR = -148                              # slightly past the sleeper's rear edge: the stripes wrap around the corner
SLOPE = 0.7                              # swoosh: 0.7 cm backward per cm down (≈55° from horizontal)
# Horizontal bands (from the top). The hood top is at y≈213-224: a side band there colors the whole
# hood top (measured in v1), so the topmost stripe is kept below y≈208.
band(-592, REAR, 201, 207, RED)          # thin red
band(-580, REAR, 186, 192, BLUE)         # thin blue
band(-545, REAR, 160, 176, RED)          # thick red
band(-542, REAR, 134, 151, BLUE)         # thick blue

# Swoosh at the front of the hood: slanted strokes going down and backward.
slash(-592, 207, -592 + SLOPE * 47, 160, 6, RED)          # thin red slanted line from the top stripe
slash(-578, 192, -578 + SLOPE * 58, 134, 16, BLUE)        # wide blue slanted line into the thick blue band

# White stars in the thick blue band (sleeper and door).
for x in (-283, -248, -213, -178):
    add(STAR, x, 142.5, LEFT, scale=13 / (0.92 * 230), color=WHITE, flags=MIRROR)

# ---------------------------------------------------------------- 3) "250" ON THE SLEEPER (per side)
# The top of the digits must stay below y≈297, otherwise they smear out over the sleeper roof (measured in v1).
H = 32                                   # digit height in cm (digit bbox ≈0.53 of 230·scale)
S = H / (0.53 * 230)
CL, DU, YD = 225, 28, 278                # center (forward distance), digit spacing, digit height
for i, d in enumerate("250"):
    du = (i - 1) * DU
    add(DIGIT[d], -CL + du, YD, LEFT, scale=S, color=BLUE)      # left side: x = -forward
    add(DIGIT[d], CL + du, YD, RIGHT, scale=S, color=BLUE)      # right side: x = +forward

# Red underline under "250".
band(-CL - 44, -CL + 44, 252, 256, RED)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
