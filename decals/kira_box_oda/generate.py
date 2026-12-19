"""Oda grocery-delivery livery for Kira_Box -> kira_box_oda.json

Theme: the Norwegian online grocer Oda's delivery trucks: an all-orange truck, the white lower-case "oda"
wordmark in the middle of the box, two halved figs with a long shadow near the front of the box, and a
lavender "parcel" shape at the rear. The cab gets a dark stripe along the door bottom and the box a white
bottom trim, as on the real trucks. The tagline ("Lave priser, levert pa dora") is left out: the game has
no letter decals and the 30-layer budget is used by the logo and figs.

Wordmark built from shapes (geometric sans): o = GeomShape_01_007-ring, d = ring + tall stem,
a = ring + x-height stem (single-storey a). Ring outer diameter = 0.969*230*scale (thumb bbox 124/128),
ring stroke = 0.18 * diameter -> stems use the same stroke width.

Coordinates (decals/reference/Kira_Box/COORDINATES.md, measured Dec. 2026):
  * Left side (yaw 90): x = -forward. Box side x -115..+298, y 91..330 (flat). Cab x -270..-115,
    door ~x -235..-150 (window y 150..230 is glass), wheel arch below y ~100 at x -200..-147.
  * Right side (yaw 270): x = +forward. Shapes are mirrored with flags 14 (front stays front); the
    wordmark is written separately per side so it reads left-to-right on both.
  * Side layers that start ahead of x -100 also paint the box front face -> keep box art at x >= -100.
  * Back (yaw 0): rear doors x +-110, y 95..327, no leak onto the sides.
Layer order: sides (trim -> figs -> parcel) -> wordmarks -> back.
"""
import json, os

NAME = "kira_box_oda"
VEHICLE = "Kira_Box"

# palette
BASE = "#F39A2B"            # base paint (243, 154, 43) oda orange
WHITE = (250, 250, 246)
DARK = (34, 34, 38)         # cab door stripe
SHADOW = (205, 104, 22)     # long fig shadow (darker orange)
SKIN = (92, 30, 60)         # fig skin, dark purple
PITH = (246, 226, 200)      # fig pith, cream
FLESH = (200, 38, 62)       # fig flesh, crimson
SEED = (250, 170, 160)      # fig centre, pale pink
LAV = (168, 150, 232)       # parcel, lavender
LAV_LT = (208, 198, 248)    # parcel top face

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"   # bbox 0.953 of 230*scale
RING = "GeomShape_01_007-ring"       # bbox 0.969 of 230*scale, stroke 23/124 of the diameter
PARA = "GeomShape_01_022-parallelogram"

layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def box(pitch, yaw, cx, cy, w, h, color, flags=12, roll=0):
    """Rectangle w (viewer-x) * h (viewer-y) in cm."""
    s = h / 115.0
    add(RECT, cx, cy, pitch, yaw, roll=roll, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


def sidebox(X0, X1, y0, y1, color):
    """Left-side box X0..X1 (left x), mirrored to the right side (flags 14)."""
    box(0, 90, (X0 + X1) / 2, (y0 + y1) / 2, X1 - X0, y1 - y0, color, flags=14)


def disc(X, y, d, color, pitch=0, yaw=90, flags=14):
    add(CIRCLE, X, y, pitch, yaw, scale=d / (0.953 * 230), color=color, flags=flags)


def fig(X, y, r):
    """Halved fig with a long shadow toward the rear/down (mirrored to both sides)."""
    disc(X + 0.45 * r, y - 0.45 * r, 2 * r, SHADOW)
    disc(X, y, 2 * r, SKIN)
    disc(X, y, 1.78 * r, PITH)
    disc(X, y, 1.5 * r, FLESH)
    disc(X, y, 0.5 * r, SEED)


def oda(yaw, Xc, yc, D, pitch=0):
    """White 'oda' wordmark centred at (Xc, yc = x-height middle), x-height/ring diameter D (cm)."""
    t = 0.185 * D                       # stroke
    g = 0.24 * D                        # letter gap
    step = D + g
    base = yc - D / 2
    for i in range(3):
        add(RING, Xc + (i - 1) * step, yc, pitch, yaw, scale=D / (0.969 * 230), color=WHITE)
    # d: tall stem on the right edge of the middle ring (ascender 1.5*D)
    sx = Xc + D / 2 - t / 2
    box(pitch, yaw, sx, base + 0.75 * D, t, 1.5 * D, WHITE)
    # a: x-height stem on the right edge of the last ring
    box(pitch, yaw, sx + step, base + D / 2, t, D, WHITE)


# ---- 1) SIDES: trim ----------------------------------------------------------------------------------
sidebox(-100, 298, 91, 101, WHITE)         # white bottom trim along the box
sidebox(-268, -118, 90, 101, DARK)         # dark stripe along the cab door bottom (above the wheel arch)

# ---- 2) SIDES: halved figs near the front of the box (shadows fall toward the rear) ------------------
fig(-58, 288, 34)                          # upper fig, just under the roof edge (top y 322)
fig(-40, 170, 44)                          # lower, bigger fig

# ---- 3) SIDES: lavender parcel at the rear of the box ------------------------------------------------
add(PARA, 262, 190, 0, 90, roll=0, scale=0.62, stretch=0.42, color=LAV, flags=14)
box(0, 90, 270, 262, 60, 16, LAV_LT, flags=14, roll=-18)

# ---- 4) WORDMARKS (separate per side so they read left-to-right) -------------------------------------
# centre of the box side: left x +92 = forward -92; right x = +forward = -92
oda(90, 92, 225, 46)
oda(270, -92, 225, 46)

# ---- 5) BACK: small wordmark on the rear doors ---------------------------------------------------------
oda(0, 0, 250, 30)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
