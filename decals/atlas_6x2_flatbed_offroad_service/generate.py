"""Offroad service truck livery for Atlas_6x2_Flatbed -> atlas_6x2_flatbed_offroad_service.json

Theme: a rugged offroad service / recovery truck. Safety-yellow base paint (#E6B422), charcoal skirt and
belt stripes, mud splatter along the bottom, SERVICE / RECOVERY lettering cut from word decals, black
hazard chevrons on the bed front, an amber beacon on the cab roof and a black racing stripe over the
roof and down the front face.

Coordinates (decals/reference/Atlas_6x2_Flatbed/COORDINATES.md, measured Dec. 2026):
  * Left side (yaw 90): position x = -forward. Bed side x -190..+505, y 118..209. Cab x -450..-190,
    door x -322..-237, window y 213..282 (glass, no decals). Wheel arch below y ~110.
  * Right side (yaw 270): x = +forward. We lay out everything with X = left-side x, and the right side
    uses -X. Text is written separately for both sides (never mirrored with flags 14).
  * Top (pitch 270): y = X (negative = forward). Cab roof y -413..-243, bed floor y -190..+505, x +-110.
  * Front (yaw 180) paints the whole front face but leaks little onto the sides; back (yaw 0) paints the
    tailgate and streaks along the bed sides from the rear to x=0, so only a band in the SAME colour as
    the side skirt is used there.
Layer order: front/back -> sides -> top -> roof beacon (draw-order rules from the Longhorn/Golima notes).
"""
import json, os

NAME = "atlas_6x2_flatbed_offroad_service"
VEHICLE = "Atlas_6x2_Flatbed"

# palette
BASE = "#E6B422"          # base paint (230, 180, 34)
CHAR = (38, 36, 33)       # charcoal bands / bumper / chevrons
BLACK = (22, 21, 19)      # lettering
MUD = (104, 72, 41)       # dry mud
MUD2 = (138, 100, 58)     # lighter mud
AMBER = (255, 140, 0)     # beacon

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"
ELLIPSE = "GeomShape_01_008-ellipse"
CHEV = "Arrows_Chevron_01"
SERVICE = "Recycling_Recycle_40"
RECOVERY = "Recycling_Recycle_37"

layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=BLACK, flags=12):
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


def word(key, X, y, scale, color=BLACK):
    """Word decal centred at left-x X, written on both sides (right side uses -X)."""
    add(key, X, y, 0, 90, scale=scale, color=color)
    add(key, -X, y, 0, 270, scale=scale, color=color)


def mirrored(key, X, y, scale, stretch=1.0, roll=0, color=MUD):
    add(key, X, y, 0, 90, roll=roll, scale=scale, stretch=stretch, color=color, flags=14)


# ---- 1) FRONT: charcoal bumper strip (front face paints almost nothing else on the sides) -----------------
box(0, 180, 0, 62, 250, 34, CHAR)
# ---- 2) BACK: tailgate skirt, same colour as the side skirt so the streaks along the bed are invisible ----
box(0, 0, 0, 129, 250, 22, CHAR)

# ---- 3) SIDES (left layout X = -forward, mirrored to the right with flags 14 for plain shapes) ----------
sidebox(-450, 505, 118, 140, CHAR)        # skirt along cab + bed
sidebox(-190, 505, 195, 203, CHAR)        # bed top rail stripe
sidebox(-450, -190, 160, 168, CHAR)       # cab belt stripe under the window

# hazard chevrons on the bed front panel (point forward; flags 14 keeps the front in front)
for X in (-160, -120, -80):
    add(CHEV, X, 168, 0, 90, roll=270, scale=0.34, color=CHAR, flags=14)

# mud splatter low on the doors and the bed (circles + ellipses, mirrored)
mirrored(ELLIPSE, -390, 130, 0.16, 1.6, 10, MUD)
mirrored(CIRCLE, -330, 128, 0.12, 1.0, 0, MUD2)
mirrored(ELLIPSE, -262, 132, 0.2, 1.8, -8, MUD)
mirrored(ELLIPSE, 60, 132, 0.2, 2.0, 6, MUD)
mirrored(CIRCLE, 215, 134, 0.13, 1.0, 0, MUD2)
mirrored(ELLIPSE, 330, 130, 0.22, 2.2, -5, MUD)

# lettering: door SERVICE (small), bed SERVICE + RECOVERY (large)
word(SERVICE, -285, 183, 0.28)
word(SERVICE, 150, 168, 0.75)
word(RECOVERY, 385, 168, 0.85)

# ---- 4) TOP -------------------------------------------------------------------------------------------
box(270, 0, 0, 150, 222, 660, CHAR)                    # bed floor mat (x +-111, y -180..480); ends before the tailgate (y 505) so the tailgate stays yellow
box(270, 0, 0, -360, 44, 300, CHAR)                    # racing stripe: roof, then down the front face
# ---- 5) BEACON on the cab roof (drawn last so it sits on the stripe) ----------------------------------
box(270, 0, 0, -300, 96, 20, CHAR)
box(270, 0, 0, -300, 86, 12, AMBER)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
