"""Generates "THE SCREAM" (SKRIK) for Golima_Semi -> golima_semi_skrik.json

Inspired by Edvard Munch's "The Scream" (Skrik). Matches ../trailer_tanko40_skrik. The tractor unit carries the sky
and the figure, and the tanker carries the rest of the landscape (fjord, bridge and the two men):
  - Fjord blue base paint (fenders, front and lower part).
  - Orange sky over the hood, door and sleeper, with wavy brush strokes in red, yellow and pale yellow.
  - Dark blue fjord wave over the hood, low bridge railing with brown-orange deck and green shoreline.
  - The screaming figure on the door (under the window), in the same style as on the tanker.
  - Orange and red center stripe on the top (hood, cab roof, sleeper roof).

Coordinates (measured, see ../reference/Golima_Semi/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Hood x≈-600..-470 (y 130..224), air filter
  -470..-420 (unpaintable), door -420..-310 (window from y≈228), sleeper -300..-150 (y 120..320).
  Top (pitch 270): hood -600..-450, cab roof -420..-310, sleeper -300..-160.
"""
import json
import math
import os

NAME = "golima_semi_skrik"
VEHICLE = "Golima_Semi"

# ---------------------------------------------------------------- palette (shared with trailer_tanko40_skrik)
FJORD = (42, 74, 140)          # base paint #2A4A8C (not used as a layer)
SKY = (226, 110, 40)           # orange sky
RED = (188, 48, 34)            # red sky strokes
YELLOW = (242, 186, 64)        # yellow sky strokes
PALE = (250, 220, 130)         # pale yellow strokes
HILL = (20, 30, 72)            # dark fjord wave
DECK = (200, 118, 60)          # bridge deck
RAIL = (78, 40, 26)            # railing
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


def bar(x0, y0, x1, y1, thick, color, below=False, yaw=LEFT, flags=MIRROR):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if below:
        cx, cy = cx + dy / L * thick / 2, cy - dx / L * thick / 2
    s = thick / 115.0
    add(RECT, cx, cy, yaw, roll=math.degrees(math.atan2(dy, dx)), scale=s,
        stretch=L / (230.0 * s), color=color, flags=flags)


def face(cx, cy, hh, yaw=LEFT, flags=MIRROR):
    """The Scream face, same proportions as on the tanker."""
    k = hh / 100.0
    oval(cx, cy + 16 * k, 62 * k, 70 * k, FACE, yaw=yaw, flags=flags)                    # skull
    oval(cx, cy - 14 * k, 40 * k, 72 * k, FACE, yaw=yaw, flags=flags)                    # narrow jaw
    for sx in (-1, 1):                          # hands against the cheeks, drawn on top with a dark edge
        oval(cx + sx * 36 * k, cy - 6 * k, 20 * k, 76 * k, ROBE, roll=-sx * 8, yaw=yaw, flags=flags)
        oval(cx + sx * 38 * k, cy - 4 * k, 15 * k, 70 * k, FACE, roll=-sx * 8, yaw=yaw, flags=flags)
    for ex in (-12, 12):
        oval(cx + ex * k, cy + 14 * k, 14 * k, 18 * k, FACE_DARK, yaw=yaw, flags=flags)  # eyes
    oval(cx, cy - 22 * k, 13 * k, 24 * k, FACE_DARK, yaw=yaw, flags=flags)               # mouth


# ---------------------------------------------------------------- 1) SKY (sides)
REAR = -146                                               # around the rear corner of the sleeper
band(-628, REAR, 150, 330, SKY)
oval(-390, 306, 560, 20, RED, roll=-2.5)                  # wavy brush strokes
oval(-330, 278, 420, 16, YELLOW, roll=3.0)
oval(-420, 248, 520, 18, RED, roll=-1.5)
oval(-360, 212, 560, 14, PALE, roll=2.0)
oval(-470, 194, 360, 16, YELLOW, roll=-3.0)

# ---------------------------------------------------------------- 2) FJORD WAVE over the hood
oval(-545, 160, 210, 58, HILL, roll=12)                   # dark wave rising toward the back
oval(-560, 168, 120, 22, SWIRL, roll=12, key=RING)        # light swirl in the wave
oval(-220, 162, 170, 34, HILL, roll=-6)                   # the wave continues on the sleeper

# ---------------------------------------------------------------- 3) THE BRIDGE (low, continues from the tanker)
B0, B1 = (-628, 112), (REAR, 150)                         # the railing rises toward the back
bar(B0[0], B0[1] + 12, B1[0], B1[1] + 12, 16, GREEN)
bar(B0[0], B0[1], B1[0], B1[1], 60, DECK, below=True)
bar(B0[0], B0[1], B1[0], B1[1], 8, RAIL)

# ---------------------------------------------------------------- 4) THE SCREAMING FIGURE on the door
FX, FY = -366, 172                                        # window from y≈228: top of the skull ≈ 213
oval(FX + 3, 132, 96, 70, ROBE, roll=6)                   # robe/shoulders around the hands
face(FX, FY, 82)

# ---------------------------------------------------------------- 5) TOP: center stripe
Y0, Y1 = -605, -150
s = (Y1 - Y0) / 115.0
add(RECT, 0, (Y0 + Y1) / 2, 0, scale=s, stretch=44 / (230.0 * s), color=SKY, pitch=TOP)
add(RECT, 0, (Y0 + Y1) / 2, 0, scale=s, stretch=14 / (230.0 * s), color=RED, pitch=TOP)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
