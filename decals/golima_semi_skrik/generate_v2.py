"""Generates "THE SCREAM" (SKRIK) rev 2 for Golima_Semi -> golima_semi_skrik_v2.json

Revision 2 (rev 1 is kept untouched). In rev 1 the tractor unit and the tanker had the same sky, the same wave and
the same bridge, so it felt like one livery drawn twice. Now they have different roles in the same painting:

  - The tractor unit is the PORTRAIT: the screaming figure in large format on the sleeper, with swirling
    rings (Munch's pulsating sky) as a halo, and shorter, steeper brush strokes around it.
  - The hood is the fjord: dark wave with a light swirl. No bridge here (the bridge is on the tanker).
  - The tanker (../trailer_tanko40_skrik/generate_v2.py) is the LANDSCAPE: bridge, railing, the two men,
    boats and horizon, but no figure.
  Shared: same palette and same base paint (fjord blue #2A4A8C).

Coordinates (measured, see ../reference/Golima_Semi/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Hood x≈-600..-470 (y 130..224), air filter
  -470..-420 (unpaintable), door -420..-310 (window from y≈228), sleeper -300..-150 (y 120..320).
  Top (pitch 270): hood -600..-450, cab roof -420..-310, sleeper -300..-160.
"""
import json
import math
import os

NAME = "golima_semi_skrik_v2"
VEHICLE = "Golima_Semi"

# ---------------------------------------------------------------- palette (shared with trailer_tanko40_skrik)
FJORD = (42, 74, 140)          # base paint #2A4A8C (not used as a layer)
SKY = (226, 110, 40)           # orange sky
RED = (188, 48, 34)            # red sky strokes
YELLOW = (242, 186, 64)        # yellow sky strokes
PALE = (250, 220, 130)         # pale yellow strokes
HILL = (20, 30, 72)            # dark fjord wave
GREEN = (38, 98, 72)           # shoreline
SWIRL = (118, 156, 210)        # light swirl in the fjord
FACE = (206, 200, 140)         # pale, yellow-green skin
FACE_DARK = (34, 40, 30)       # eyes / mouth
ROBE = (30, 26, 40)            # robe

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"
RING = "GeomShape_01_007-ring"

LEFT, RIGHT = 90, 270
TOP = 270
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=FACE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 246.0


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


def oval(cx, cy, w, h, color, roll=0, yaw=LEFT, flags=MIRROR, key=CIRCLE):
    add(key, cx, cy, yaw, roll=roll, scale=h / 230.0, stretch=w / h, color=color, flags=flags)


def face(cx, cy, hh, yaw=LEFT, flags=MIRROR):
    """The Scream face (same proportions as rev 1 and the tanker)."""
    k = hh / 100.0
    oval(cx, cy + 16 * k, 62 * k, 70 * k, FACE, yaw=yaw, flags=flags)                    # skull
    oval(cx, cy - 14 * k, 40 * k, 72 * k, FACE, yaw=yaw, flags=flags)                    # narrow jaw
    for sx in (-1, 1):                          # hands against the cheeks, drawn on top with a dark edge
        oval(cx + sx * 36 * k, cy - 6 * k, 20 * k, 76 * k, ROBE, roll=-sx * 8, yaw=yaw, flags=flags)
        oval(cx + sx * 38 * k, cy - 4 * k, 15 * k, 70 * k, FACE, roll=-sx * 8, yaw=yaw, flags=flags)
    for ex in (-12, 12):
        oval(cx + ex * k, cy + 14 * k, 14 * k, 18 * k, FACE_DARK, yaw=yaw, flags=flags)  # eyes
    oval(cx, cy - 22 * k, 13 * k, 24 * k, FACE_DARK, yaw=yaw, flags=flags)               # mouth


# ---------------------------------------------------------------- 1) SKY (upper part of the cab only)
REAR = -146                                               # around the rear corner of the sleeper
band(-628, REAR, 196, 330, SKY)
oval(-470, 262, 300, 22, RED, roll=-9)                    # short, steep strokes (the tanker has long, flat ones)
oval(-390, 296, 260, 18, YELLOW, roll=8)
oval(-505, 214, 240, 14, PALE, roll=-6)
oval(-350, 224, 150, 14, RED, roll=10)

# ---------------------------------------------------------------- 2) THE FJORD on the hood
oval(-540, 164, 220, 60, HILL, roll=10)                   # dark wave
oval(-545, 166, 150, 34, SWIRL, roll=10, key=RING)        # light swirl
oval(-548, 167, 66, 15, SWIRL, roll=10, key=RING)         # inner ring

# ---------------------------------------------------------------- 3) HALO behind the figure (swirling rings)
GX, GY = -224, 232                                        # the sleeper, x -300..-150, y 120..320
oval(GX, GY, 214, 214, RED, key=RING)
oval(GX, GY, 168, 168, YELLOW, key=RING)
oval(GX, GY, 124, 124, PALE, key=RING)

# ---------------------------------------------------------------- 4) THE SCREAMING FIGURE (large, on the sleeper)
oval(GX + 4, 150, 150, 120, ROBE, roll=5)                 # robe / shoulders
face(GX, GY, 118)

# ---------------------------------------------------------------- 5) transition on the door
oval(-366, 148, 140, 40, HILL, roll=-5)                   # the fjord wave continues under the window
oval(-380, 128, 200, 16, GREEN, roll=3)                   # shoreline at the bottom

# ---------------------------------------------------------------- 6) TOP: swirling center stripe
Y0, Y1 = -605, -150
s = (Y1 - Y0) / 115.0
add(RECT, 0, (Y0 + Y1) / 2, 0, scale=s, stretch=44 / (230.0 * s), color=RED, pitch=TOP)
add(RECT, 0, (Y0 + Y1) / 2, 0, scale=s, stretch=14 / (230.0 * s), color=PALE, pitch=TOP)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
