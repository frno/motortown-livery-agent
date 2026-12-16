"""Generates "SKRIK" (The Scream) rev 2 for Trailer_Tanko40 -> trailer_tanko40_skrik_v2.json

Revision 2 (rev 1 is kept untouched). In rev 1 the tanker and the tractor unit had the same sky, the same wave and
the same bridge, so it felt like one livery drawn twice. Now they have different roles in the same painting:

  - The tanker is the LANDSCAPE: long flat brush strokes, green shore, bridge with railing posts heading toward
    a vanishing point, the two men and two small boats in the fjord. NO figure on the sides.
  - Rear end cap: sunset over the bridge with the two men seen from behind.
  - The tractor unit (../golima_semi_skrik/generate_v2.py) is the PORTRAIT: the large screaming figure
    with swirling rings.
  Shared: same palette and same base paint (fjord blue #2A4A8C).

Coordinates (measured, see ../reference/Trailer_Tanko40/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Tank x≈-600..+650, y 145..395.
  End caps: circle r≈123 about y≈270, layers within ±90 and before the side layers. Ladder at the rear x +47..+90.
"""
import json
import math
import os

NAME = "trailer_tanko40_skrik_v2"
VEHICLE = "Trailer_Tanko40"

# ---------------------------------------------------------------- palette (shared with golima_semi_skrik)
SKY = (226, 110, 40)           # orange sky
RED = (188, 48, 34)            # red sky strokes
YELLOW = (242, 186, 64)        # yellow sky strokes
PALE = (250, 220, 130)         # pale yellow strokes / reflection
HILL = (20, 30, 72)            # dark horizon
DECK = (200, 118, 60)          # bridge deck
DECK_DARK = (140, 52, 32)      # plank line
RAIL = (78, 40, 26)            # railing
GREEN = (38, 98, 72)           # shoreline
ROBE = (30, 26, 40)            # the two men / boats

RECT = "GeomShape_01_002-rectangle"     # 230 x 115 per scale
CIRCLE = "GeomShape_01_001-circle"      # 230 x 230 per scale, stretch scales the width

LEFT, RIGHT, FRONT, BACK = 90, 270, 180, 0
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=PALE, flags=12, pitch=0):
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


# ---------------------------------------------------------------- 1) SKY and shore
HOR = 290                                                # horizon
band(-650, 670, HOR, 410, SKY)
oval(-430, HOR - 6, 560, 130, GREEN)                     # green shore that winds up at the front
oval(170, HOR + 2, 1000, 18, HILL)                       # dark horizon line at the back
oval(40, 372, 1100, 24, RED, roll=1.0)                   # long, flat brush strokes
oval(-120, 340, 900, 20, YELLOW, roll=-1.5)
oval(330, 316, 640, 14, PALE, roll=1.2)
oval(380, 392, 500, 14, YELLOW, roll=-1.0)

# ---------------------------------------------------------------- 2) THE FJORD: two small boats
oval(-40, 262, 56, 9, ROBE)
oval(-40, 270, 4, 24, ROBE)                              # mast
oval(215, 268, 40, 7, ROBE)

# ---------------------------------------------------------------- 3) THE BRIDGE
VP = (450, HOR)                                          # vanishing point
R0 = (-660, 162)                                         # railing at the front (low)
bar(R0[0], R0[1] + 14, VP[0], VP[1] + 6, 22, GREEN)      # green shoreline above the railing
bar(R0[0], R0[1], VP[0], VP[1], 210, DECK, below=True)   # bridge deck below the railing
band(VP[0] - 2, 670, 120, HOR, DECK)                     # bridge behind the vanishing point
bar(R0[0], R0[1] - 45, VP[0], VP[1], 7, DECK_DARK)       # plank line toward the vanishing point
bar(R0[0], R0[1], VP[0], VP[1], 10, RAIL)                # the railing
for t in (0.2, 0.45, 0.68):                              # railing posts (smaller toward the vanishing point)
    px = R0[0] + t * (VP[0] - R0[0])
    py = R0[1] + t * (VP[1] - R0[1])
    w, h = 12 * (1 - t) + 3, 80 * (1 - t) + 8
    band(px - w / 2, px + w / 2, py, py + h, RAIL)
for mx in (488, 514):                                    # the two men at the end of the bridge (small, narrow)
    oval(mx, 302, 10, 46, ROBE)

# ---------------------------------------------------------------- 4) REAR END CAP (last, within ±90)
# Sunset over the fjord and the bridge. The ladder stands at x +47..+90, kept to x<+30.
oval(0, 270, 172, 172, SKY, yaw=BACK, flags=12)
oval(-14, 255, 120, 120, YELLOW, yaw=BACK, flags=12)     # sun
oval(-14, 255, 80, 80, PALE, yaw=BACK, flags=12)
band(-86, 28, 180, 214, DECK, yaw=BACK, flags=12)        # bridge deck at the bottom
band(-86, 28, 212, 234, HILL, yaw=BACK, flags=12)        # horizon: the sun sets behind the fjord (no "eyes")

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")

