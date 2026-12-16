"""Generates the "Postman Pat" post van livery for Lamas -> lamas_postman_pat.json

Post-van red base paint (#D6202A) with a gold stripe along the whole body, the lettering "POST" on the rear side
panel, "SERVICE" under the stripe on the cab door and Jess the black cat on a cream disc on the sliding door.

The game has no letters, only whole words, so "POST" is cut out of other word decals. A letter is a word decal with
the unwanted letters covered by rectangles in the BASE PAINT colour (red):
  P = SEOGUIPO (Recycling_Recycle_29) minus "SEOGUI" (left cover) and "O" (right cover)
  O = GeomShape_01_007-ring squeezed to an ellipse (no cover needed)
  S = SERVICE (Recycling_Recycle_40) minus "ERVICE" (right cover)
  T = TRANSPORT (Recycling_Recycle_39) minus "RANSPORT" (right cover)
Letters are drawn left to right, so a later letter overwrites the cover of an earlier one. The covers are long
(about 100 cm), so keep them out of the height range of the gold stripe (y 91..99) and draw the badge after them.

Coordinates (measured, see ../reference/Lamas/COORDINATES.md), left side yaw 90, x = -forward:
  cab door x -139..-36 (window y 122..160, handle x -59..-45 y 104..109), sliding door x -26..70 (y 40..168),
  rear side panel x 70..164 (dark moulding y 82..88). Wheel arches: front x -107..-53, rear x 77..131, y < 63.
  Right side yaw 270: x = +forward, so every feature sits at the mirrored x, text still reads left to right.
  Back (yaw 0) streaks along the sides from the rear to x = 0, which makes the gold back band a side stripe too.
"""
import json
import os

NAME = "lamas_postman_pat"
VEHICLE = "Lamas"

RED = (214, 32, 42)                      # base paint #D6202A (colour of the cover rectangles)
GOLD = (255, 212, 40)                    # #FFD428
CREAM = (255, 241, 207)                  # #FFF1CF
BLACK = (20, 20, 22)                     # #141416

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"
RING = "GeomShape_01_007-ring"
CAT = "Halloween_Cat03"                  # sitting cat, same decal on both sides
CAT_RIGHT = "Halloween_Cat03"            # mirrored cat for the right side view
W_P = "Recycling_Recycle_29"             # SEOGUIPO
W_S = "Recycling_Recycle_40"             # SERVICE
W_T = "Recycling_Recycle_39"             # TRANSPORT

LEFT, RIGHT = 90, 270
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=GOLD, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 240.0   # width of a rectangle at scale 1, stretch 1 (re-measure in the renders)
KX = 1.09        # word decals are ~9 % wider than 230*scale per 128 px (measured in render v1: S/T sat 5-10 cm too far left)
KY = 0.97        # ... and ~3 % lower than 230*scale per 128 px


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=12):
    """Flat band x0..x1, y0..y1 in cm (rectangle)."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


# Thumbnail columns (128 px) of the wanted letter and the cover boundaries, from decals/reference/decal_catalog/thumbs.
# cap_rows = height of the letter in thumbnail pixels. Text rows are centred on the decal position y.
LETTERS = {
    "P": dict(key=W_P, c0=92, c1=103, cap_rows=18, left_gap=90.5, right_gap=104.5),   # SEOGUI|P|O
    "S": dict(key=W_S, c0=4, c1=18, cap_rows=24, left_gap=None, right_gap=20.0),      # S|ERVICE
    "T": dict(key=W_T, c0=2, c1=11, cap_rows=18, left_gap=None, right_gap=12.5),      # T|RANSPORT
}
CAP = 26.0                                # cap height of "POST" in cm
GAP = 4.5                                 # space between letters in cm
O_W = 19.0                                # width of the ring "O"


def letter(ch, x_left, y, yaw):
    """Draw letter `ch` from its word decal with the left edge of the letter at x_left. Returns the right edge."""
    d = LETTERS[ch]
    s = CAP / (d["cap_rows"] / 128.0 * 230.0 * KY)
    u = 230.0 * KX * s / 128.0            # cm per thumbnail column
    xc = x_left - (d["c0"] - 64) * u      # decal position so that column c0 starts at x_left

    def colx(c):
        return xc + (c - 64) * u

    add(d["key"], xc, y, yaw, scale=s, color=GOLD)
    h = CAP * 1.7
    if d["left_gap"] is not None:         # cover everything left of the letter
        band(colx(-2), colx(d["left_gap"]), y - h / 2, y + h / 2, RED, yaw)
    band(colx(d["right_gap"]), colx(130), y - h / 2, y + h / 2, RED, yaw)   # cover all right of it
    return x_left + (d["c1"] + 1 - d["c0"]) * u


def post(x_left, y, yaw):
    """The word POST with the left edge of the P at x_left. Returns the total width."""
    x = letter("P", x_left, y, yaw) + GAP
    add(RING, x + O_W / 2, y, yaw, scale=CAP / (126 / 128.0 * 230.0), stretch=O_W / CAP, color=GOLD)
    x += O_W + GAP
    x = letter("S", x, y, yaw) + GAP
    x = letter("T", x, y, yaw)
    return x - x_left


def service(xc, y, cap, yaw):
    """The whole word SERVICE, cap height `cap` cm, centred on xc."""
    add(W_S, xc, y, yaw, scale=cap / (24 / 128.0 * 230.0 * KY), color=GOLD)


def badge(x, y, yaw):
    """Cream disc with Jess the black cat."""
    add(CIRCLE, x, y, yaw, scale=62.0 / (122 / 128.0 * 230.0), color=CREAM)
    add(CAT, x, y, yaw, scale=50.0 / (124 / 128.0 * 230.0), color=BLACK)


# The word width does not depend on the position: measure it once with a dry run (the layers are discarded).
_n = len(layers)
POST_W = post(0.0, 0.0, LEFT)
del layers[_n:]

# ---- 1) STRIPES: black pin line + gold band along the whole body (mirrored to the right side)
band(-166, 172, 62, 67, BLACK, LEFT, MIRROR)
band(-166, 172, 68, 77, GOLD, LEFT, MIRROR)

# ---- 2) TEXT (covers are long, so all text comes before the badge)
Y_POST = 116.0
X_POST_L = 117.0 - POST_W / 2             # centre of the rear side panel x 70..165
post(X_POST_L, Y_POST, LEFT)
post(-(X_POST_L + POST_W), Y_POST, RIGHT)  # right side: mirrored x, the text still reads left to right
service(-87.0, 92.0, 15.0, LEFT)
service(87.0, 92.0, 15.0, RIGHT)

# ---- 3) BADGE with Jess on the sliding door
badge(29.0, 118.0, LEFT)
badge(-29.0, 118.0, RIGHT)

# ---- 4) FRONT and BACK gold bands at the stripe height
band(-70, 70, 68, 77, GOLD, 180)
band(-70, 70, 68, 77, GOLD, 0)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out, "POST width", round(POST_W, 1))



