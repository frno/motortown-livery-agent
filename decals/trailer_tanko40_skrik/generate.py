"""Generates "SKRIK" (The Scream) for Trailer_Tanko40 -> trailer_tanko40_skrik.json

Inspired by Edvard Munch's "The Scream" (1893/1910). Matches ../golima_semi_skrik. The bridge railing
starts low at the front and rises toward the rear to a vanishing point at the back of the tank. Seen from the right side
(front to the right), the tank gets the same composition as the painting: the figure on the right, the two men
far to the left at the end of the bridge. The left side is a mirror image.

  - Fjord-blue base paint (the largest surface, zero layers).
  - Orange sky at the top with brush strokes (long, pointed ellipses) in red, yellow and pale yellow.
  - Green shore that winds up at the front, and a dark horizon line.
  - Bridge railing and brown-orange bridge toward the vanishing point, green shoreline, light swirl in the fjord.
  - The two men at the end of the bridge.
  - The screaming figure (robe, hands, skull, eyes, mouth) in the front third.
  - Screaming face on the rear end cap (facing the traffic behind). The front end cap has no layers of its own.

Coordinates (measured, see ../reference/Trailer_Tanko40/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Tank x≈-600..+650, y 145..395.
  End caps: circle r≈123 about y≈270, layers within ±90 and before the side layers. Ladder at the rear x +47..+90.
"""
import json
import math
import os

NAME = "trailer_tanko40_skrik"
VEHICLE = "Trailer_Tanko40"

# ---------------------------------------------------------------- palette (shared with golima_semi_skrik)
FJORD = (42, 74, 140)          # base paint #2A4A8C (not used as a layer)
SKY = (226, 110, 40)           # orange sky
RED = (188, 48, 34)            # red sky strokes
YELLOW = (242, 186, 64)        # yellow sky strokes
PALE = (250, 220, 130)         # pale yellow strokes / reflection
HILL = (20, 30, 72)            # dark hills and horizon
DECK = (200, 118, 60)          # bridge deck
DECK_DARK = (140, 52, 32)      # plank line
RAIL = (78, 40, 26)            # railing
GREEN = (38, 98, 72)           # shoreline
SWIRL = (118, 156, 210)        # light swirl in the fjord
FACE = (206, 200, 140)         # pale, yellow-green skin
FACE_DARK = (34, 40, 30)       # eyes / mouth
ROBE = (30, 26, 40)            # robe / the two men

RECT = "GeomShape_01_002-rectangle"     # 230 x 115 per scale
CIRCLE = "GeomShape_01_001-circle"      # 230 x 230 per scale, stretch scales the width
RING = "GeomShape_01_007-ring"

LEFT, RIGHT, FRONT, BACK = 90, 270, 180, 0
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=FACE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 246.0


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    """Horizontal band x0..x1, y0..y1 (cm)."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


def oval(cx, cy, w, h, color, roll=0, yaw=LEFT, flags=MIRROR, key=CIRCLE):
    """Ellipse w x h (cm) before rotation."""
    add(key, cx, cy, yaw, roll=roll, scale=h / 230.0, stretch=w / h, color=color, flags=flags)


def bar(x0, y0, x1, y1, thick, color, below=False, yaw=LEFT, flags=MIRROR):
    """Straight, slanted beam from (x0,y0) to (x1,y1). below=True: the line is the top edge, the beam lies below."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if below:
        cx, cy = cx + dy / L * thick / 2, cy - dx / L * thick / 2
    s = thick / 115.0
    add(RECT, cx, cy, yaw, roll=math.degrees(math.atan2(dy, dx)), scale=s,
        stretch=L / (230.0 * s), color=color, flags=flags)


def face(cx, cy, hh, yaw=LEFT, flags=MIRROR, hands=True):
    """The Scream face. cy = middle of the head, hh = head height (cm). Pear shape: wide skull, narrow jaw."""
    k = hh / 100.0
    oval(cx, cy + 16 * k, 62 * k, 70 * k, FACE, yaw=yaw, flags=flags)        # skull
    oval(cx, cy - 14 * k, 40 * k, 72 * k, FACE, yaw=yaw, flags=flags)        # narrow jaw
    if hands:                                   # hands against the cheeks, drawn on top: dark edge against the face
        for sx in (-1, 1):
            oval(cx + sx * 36 * k, cy - 6 * k, 20 * k, 76 * k, ROBE, roll=-sx * 8, yaw=yaw, flags=flags)
            oval(cx + sx * 38 * k, cy - 4 * k, 15 * k, 70 * k, FACE, roll=-sx * 8, yaw=yaw, flags=flags)
    for ex in (-12, 12):                                                     # hollow eyes
        oval(cx + ex * k, cy + 14 * k, 14 * k, 18 * k, FACE_DARK, yaw=yaw, flags=flags)
    oval(cx, cy - 22 * k, 13 * k, 24 * k, FACE_DARK, yaw=yaw, flags=flags)   # open mouth


# ---------------------------------------------------------------- 1) SKY
# (The front end cap gets no layers of its own: the side layers wrap around it and give a small landscape.)
HOR = 290                                                # horizon
band(-650, 670, HOR, 410, SKY)
oval(-430, HOR - 6, 540, 120, GREEN)                     # green shore that winds up at the front
oval(170, HOR + 2, 1000, 18, HILL)                       # dark horizon line at the back
oval(120, 374, 920, 26, RED, roll=1.0)                   # brush strokes
oval(-60, 342, 820, 22, YELLOW, roll=-1.5)
oval(320, 318, 600, 14, PALE, roll=1.2)

# ---------------------------------------------------------------- 2) FJORD (the base paint)
oval(-30, 264, 190, 30, SWIRL, key=RING)                 # swirl

# ---------------------------------------------------------------- 3) THE BRIDGE
VP = (450, HOR)                                          # vanishing point
R0 = (-660, 162)                                         # railing at the front (low)
bar(R0[0], R0[1] + 14, VP[0], VP[1] + 6, 22, GREEN)      # green shoreline above the railing
bar(R0[0], R0[1], VP[0], VP[1], 210, DECK, below=True)   # bridge deck below the railing
band(VP[0] - 2, 670, 120, HOR, DECK)                     # bridge behind the vanishing point
bar(R0[0], R0[1] - 45, VP[0], VP[1], 7, DECK_DARK)       # plank line toward the vanishing point
bar(R0[0], R0[1], VP[0], VP[1], 10, RAIL)                # the railing
for mx in (488, 514):                                    # the two men at the end of the bridge (small, narrow)
    oval(mx, 302, 10, 46, ROBE)

# ---------------------------------------------------------------- 4) THE SCREAMING FIGURE
FX, FY = -280, 304                                       # middle of the head (front third)
oval(FX + 8, 196, 96, 170, ROBE, roll=6)                 # robe (stands in front of the railing)
face(FX, FY, 112)

# ---------------------------------------------------------------- 5) REAR END CAP (last, within ±90)
# Layers within ±90 do not leak onto the sides, and by placing them last they cover the side leakage.
oval(0, 270, 172, 172, SKY, yaw=BACK, flags=12)
face(-14, 266, 96, yaw=BACK, flags=12, hands=False)      # kept to x<+30, the ladder stands at +47..+90

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
