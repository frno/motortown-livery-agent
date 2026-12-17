"""Rural delivery truck livery for Atlas_6x2_Flatbed -> atlas_6x2_flatbed_rural_delivery.json

Theme: a green delivery truck that brings goods to people who live far out in the countryside
("DISTRICT EXPRESS"). Forest-green base paint (#1F5A32), dark pine skirt, a gold "road" line, cream
lettering, and a small remote landscape on the rear of the bed (sun, snow-capped mountains, pine trees
and a lone red-roofed house). Door badge: cream circle with a red heart. Gold stripe over the cab roof.

Coordinates (decals/reference/Atlas_6x2_Flatbed/COORDINATES.md, measured Dec. 2026):
  * Left side (yaw 90): x = -forward. Bed side x -190..+505, y 119..209. Cab x -437..-190,
    door x -322..-237 (y 105..205, handle x -295 y 143), window y 213..282 (glass).
  * Right side (yaw 270): x = +forward. Plain shapes are mirrored with flags 14 (front stays front).
    Text is written separately per side, same reading order. The right exhaust stack (forward
    +205..+230) is kept clear: the bed text spans forward -181..+181.
  * Top (pitch 270): cab roof y -413..-243, bed floor y -180..+495 (x +-111). A roof band wraps down
    the cab front face (used on purpose for the gold stripe).
  * Back (yaw 0) streaks along both bed sides -> the tailgate band uses the skirt colour.
Layer order: front -> back -> sides -> top.
"""
import json, os

NAME = "atlas_6x2_flatbed_rural_delivery"
VEHICLE = "Atlas_6x2_Flatbed"

# palette
BASE = "#1F5A32"          # base paint (31, 90, 50) forest green
PINE = (14, 46, 26)       # dark pine green: skirt, bumper, floor, trees
CREAM = (240, 232, 205)   # lettering, rail, house, badge, snow
GOLD = (236, 184, 40)     # road line, sun, roof stripe
RED = (196, 38, 44)       # heart, house roof
MOUNT = (74, 122, 96)     # misty green-grey mountains (lighter than the base)

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"   # bbox 0.95 of 230*scale
TRI = "GeomShape_01_012-triangle"    # apex up at roll 0; bbox 0.96 wide x 0.83 high of 230*scale
HEART = "GeomShape_01_025-heart"     # bbox 0.96 x 0.87 of 230*scale
DISTRICT = "Recycling_Recycle_23"
EXPRESS = "Recycling_Recycle_42"

layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=PINE, flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def box(pitch, yaw, cx, cy, w, h, color, flags=12):
    """Rectangle w (viewer-x) * h (viewer-y) in cm, roll 0."""
    s = h / 115.0
    add(RECT, cx, cy, pitch, yaw, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


def sidebox(X0, X1, y0, y1, color):
    """Left-side box from X0..X1 (left x), mirrored to the right side (flags 14)."""
    box(0, 90, (X0 + X1) / 2, (y0 + y1) / 2, X1 - X0, y1 - y0, color, flags=14)


def tri(X, base_y, h, w, color):
    """Upward triangle on both sides (flags 14), base line at base_y, height h, width w (cm)."""
    s = h / (0.83 * 230)
    add(TRI, X, base_y + h / 2, 0, 90, scale=s, stretch=w / (0.96 * 230 * s), color=color, flags=14)


def mountain(X, base_y, h, w, cap):
    """Mountain + snow cap (cap = fraction of the height that is snow)."""
    tri(X, base_y, h, w, MOUNT)
    tri(X, base_y + h * (1 - cap), h * cap, w * cap, CREAM)

# ---- 1) FRONT: dark bumper strip ----------------------------------------------------------------------
box(0, 180, 0, 62, 250, 34, PINE)
# ---- 2) BACK: tailgate skirt in the skirt colour (the back projection streaks along the bed sides) -------
box(0, 0, 0, 129, 250, 22, PINE)

# ---- 3) SIDES -------------------------------------------------------------------------------------------
sidebox(-450, 505, 118, 140, PINE)        # skirt along cab + bed
sidebox(-450, 505, 142, 146, GOLD)        # gold "road" line, also the ground line of the landscape
sidebox(-190, 505, 199, 206, CREAM)       # cream bed top rail
sidebox(-450, -190, 196, 200, CREAM)      # cab belt line under the window (continues the rail)

# landscape on the rear of the bed (left x 250..500 = forward -250..-500), back to front
add(CIRCLE, 455, 184, 0, 90, scale=30 / (0.95 * 230), color=GOLD, flags=14)   # sun (d 30 cm)
mountain(330, 146, 50, 150, 0.3)          # big mountain
mountain(430, 146, 38, 120, 0.32)         # smaller mountain in front of the sun
for X, h, w in ((268, 40, 22), (290, 30, 17), (488, 34, 19)):
    tri(X, 146, h, w, PINE)               # pine trees
# lone house in front of the big mountain
box(0, 90, 375, 156, 24, 20, CREAM, flags=14)   # walls y 146..166
tri(375, 166, 13, 32, RED)                      # roof
box(0, 90, 375, 152, 6, 12, PINE, flags=14)     # door

# door badge: cream circle with a red heart (handle at x -295, y 143 stays clear)
add(CIRCLE, -278, 176, 0, 90, scale=44 / (0.95 * 230), color=CREAM, flags=14)
add(HEART, -278, 175, 0, 90, scale=26 / (0.96 * 230), color=RED, flags=14)

# lettering DISTRICT EXPRESS on the front part of the bed, cream. Word width ~0.91*230*scale, cap height
# ~0.17*230*scale -> scale 0.72: ~172 x 28 cm, centres +-95 span forward -181..+181 with a ~18 cm gap
# (bed front at forward +190, right exhaust at +205). Right side uses x = +forward, same reading order.
TS, TY = 0.72, 172   # rd1 measured: rendered word width ~1.04*230*scale (0.8 -> 192 cm, words touched)
add(DISTRICT, -95, TY, 0, 90, scale=TS, color=CREAM)    # left: DISTRICT at forward +95
add(EXPRESS, 95, TY, 0, 90, scale=TS, color=CREAM)      # left: EXPRESS at forward -95
add(DISTRICT, -95, TY, 0, 270, scale=TS, color=CREAM)   # right: DISTRICT at forward -95
add(EXPRESS, 95, TY, 0, 270, scale=TS, color=CREAM)     # right: EXPRESS at forward +95

# ---- 4) TOP (after the sides, which also paint the floor/roof) -----------------------------------------
box(270, 0, 0, 150, 222, 660, PINE)       # bed floor mat (y -180..480), tailgate stays clear
box(270, 0, 0, -360, 40, 300, GOLD)       # gold stripe over the roof, wraps down the front face

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
