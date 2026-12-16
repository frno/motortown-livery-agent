"""Generates the synthwave livery "NEON HORIZON" for Atlas_8x4_Dump -> atlas_8x4_dump_neon_horizon.json

Idea: the whole truck is one retro-futuristic sunset (synthwave / outrun).
  - Cab: neon cyan with three "sunset" stripes (yellow/orange/magenta) that wrap around the front.
  - Cargo bed (both sides): sky in three bands (violet -> purple -> pink), striped half-sun
    (yellow/orange), mountains with a neon cyan edge, cyan horizon and magenta grid lines.
  - Tailgate: its own striped sun on the same horizon; the sky colors continue around the corner.
  - Front: stripes around the grille and a magenta bumper.
  - Cargo bed floor: neon perspective grid (visible when the bed is tipped).

Coordinates (measured, see ../reference/Atlas_8x4_Dump/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward (cab x≈-443..-211, cargo bed x≈-211..436), y = height.
         flags 14 mirrors to the right side with the front still in front.
  Rear:  yaw 0,   x = viewer-right, y = height (tailgate y≈130..297, ±125).
  Front: yaw 180, x = viewer-right, y = height.
  Top:   pitch 270, roll 0 = native x across, y negative = forward. Floor y≈130-145 cm above the ground.

Projection rules (measured with calibration renders, see COORDINATES.md):
  - The last layer wins on all surfaces the projection hits.
  - Side projections are stretched out over the front, tailgate, roof and cargo bed floor within their x/y field.
    This is exploited: the sky bands go to x=450 and color the edges of the tailgate, the cab stripes color the front.
  - Rear decals wider than ±100 and front decals wider than ±118 bleed onto the side walls.
  - Top decals must be drawn after the sides, otherwise the floor is painted over by the side bands.
  Order therefore: sides -> floor (top) -> rear (±100) -> front (±118).
"""
import json
import math
import os

NAME = "atlas_8x4_dump_neon_horizon"
BASE = "#120a2a"                 # base paint in the game: deep indigo

# Palette
CYAN = (0, 214, 230)             # cab
NEON = (0, 240, 255)             # horizon/grid
MAGENTA = (255, 42, 138)
YELLOW = (255, 211, 25)
ORANGE = (255, 110, 20)
SKY_TOP = (59, 15, 122)          # violet
SKY_MID = (142, 36, 170)         # purple
SKY_LOW = (255, 45, 120)         # pink glow at the horizon
MOUNTAIN = (30, 10, 62)          # mountain silhouette
STARLIGHT = (255, 236, 250)      # stars

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"
SEMI = "GeomShape_01_017-semicircle"
TRI = "GeomShape_01_012-triangle"
STAR = "GeomShape_01_021-star"

LEFT, BACK, FRONT = 90, 0, 180
MIRROR = 14                      # 12 + mirror to the opposite side
layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=(255, 255, 255), flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def rect(x0, x1, y0, y1, yaw, color, pitch=0, flags=12):
    """Axis-parallel rectangle x0..x1, y0..y1 (cm in the view's coordinates).
    The rectangle is ≈230×115 per scale: scale gives height, stretch gives width."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, pitch, yaw, scale=s, stretch=w / (230.0 * s),
        color=color, flags=flags)


def line(cx, cy, length, thick, yaw, color, pitch=0, roll=0, flags=12):
    """Thin stroke centered at (cx, cy). roll 0 = along the view's x axis."""
    s = thick / 115.0
    add(RECT, cx, cy, pitch, yaw, roll=roll, scale=s, stretch=length / (230.0 * s), color=color, flags=flags)


def sun(cx, cy, r, yaw, flags, stripes):
    """Striped synthwave sun: yellow circle, orange lower half, stripes in the sky's colors."""
    add(CIRCLE, cx, cy, 0, yaw, scale=2 * r / (0.95 * 230), color=YELLOW, flags=flags)
    # The semicircle (bbox 0.98×0.49, centered) is flipped (roll 180) and placed on the lower half.
    add(SEMI, cx, cy - r / 2, 0, yaw, roll=180, scale=2 * r / (0.98 * 230), color=ORANGE, flags=flags)
    for y, h, c in stripes:
        line(cx, y, 2 * r + 12, h, yaw, c, flags=flags)


def mountain(cx, base_y, height, width, yaw, color, flags):
    """Triangle (bbox 0.97×0.84 of the texture, tip up at roll 0) with its base line at base_y."""
    s = height / (0.84 * 230)
    add(TRI, cx, base_y + height / 2, 0, yaw, scale=s, stretch=width / (0.97 * 230 * s), color=color, flags=flags)



# ================================================================ LAYOUT
HORIZON = 178                    # horizon line (cm above the ground), shared by sides and tailgate
SKY = [(HORIZON, 214, SKY_LOW), (214, 252, SKY_MID), (252, 300, SKY_TOP)]
BED0, BED1 = -209, 450           # sides of the cargo bed (x=450 also includes the edges of the tailgate)

# ---------------------------------------------------------------- 1) SIDES (mirrored, yaw 90)
# Cab: cyan from bumper to roof (also covers the front and roof via the side projection).
rect(-470, -212, 20, 330, LEFT, CYAN, flags=MIRROR)
# "Sunset" stripes over the cab: wrap around the whole front.
for y, c in ((150, YELLOW), (136, ORANGE), (122, MAGENTA)):
    line(-345, y, 250, 9, LEFT, c, flags=MIRROR)
# Cargo bed: sky in three bands (also bleeds out over the slanted walls and the edges of the tailgate).
# Below the horizon the base paint (deep indigo) remains as a night ground.
for y0, y1, c in SKY:
    rect(BED0, BED1, y0, y1, LEFT, c, flags=MIRROR)
# Twinkling stars (8-pointed) in the topmost, most violet band.
add(STAR, -150, 279, 0, LEFT, scale=0.085, color=STARLIGHT, flags=MIRROR)
add(STAR, 300, 280, 0, LEFT, scale=0.06, color=STARLIGHT, flags=MIRROR)   # (near x≈400 it leaks over the tailgate)
# Striped half-sun standing on the horizon.
SUN_X, SUN_R = 140, 92
add(SEMI, SUN_X, HORIZON + SUN_R / 2, 0, LEFT, scale=2 * SUN_R / (0.98 * 230), color=YELLOW, flags=MIRROR)
add(SEMI, SUN_X, HORIZON + SUN_R * 0.22, 0, LEFT, scale=2 * SUN_R * 0.88 / (0.98 * 230),
    stretch=1 / 0.88, color=ORANGE, flags=MIRROR)          # orange lower part (flatter semicircle)
for y, h in ((HORIZON + 58, 3), (HORIZON + 40, 5), (HORIZON + 22, 7)):
    line(SUN_X, y, 2 * SUN_R + 10, h, LEFT, SKY_MID if y > HORIZON + 50 else SKY_LOW, flags=MIRROR)
# Mountains with a neon edge: cyan triangle behind, slightly smaller dark triangle in front (gives a 3 cm edge line).
for cx, hgt, wid in ((-60, 78, 250), (330, 56, 200)):
    mountain(cx, HORIZON, hgt, wid, LEFT, NEON, MIRROR)
    mountain(cx, HORIZON, hgt - 5, wid - 12, LEFT, MOUNTAIN, MIRROR)
# Horizon and grid lines (outrun floor) below the horizon.
line((BED0 + BED1) / 2, HORIZON, BED1 - BED0, 4, LEFT, NEON, flags=MIRROR)
# (The cargo bed floor is at y≈130-145: lines there would color the whole floor. Keep them above 147.)
line((BED0 + BED1) / 2, 165, BED1 - BED0, 3, LEFT, MAGENTA, flags=MIRROR)
line((BED0 + BED1) / 2, 151, BED1 - BED0, 4, LEFT, MAGENTA, flags=MIRROR)

# ---------------------------------------------------------------- 2) FLOOR (top, pitch 270)
# The floor (x ±80, y -155..400) already gets a dark ground color from the ground band in the side projection.
# Drawn after the sides: neon perspective grid on top.
for side in (-1, 1):
    xa, ya, xb, yb = 64 * side, 365, 20 * side, -145     # longitudinal lines that meet toward the front
    length = math.hypot(xa - xb, ya - yb)                # (ends at y=365, otherwise they hit the tailgate)
    ang = math.degrees(math.atan2(xa - xb, ya - yb))
    line((xa + xb) / 2, (ya + yb) / 2, length, 4, 0, NEON, pitch=270, roll=90 - ang)
for y, half in ((300, 60), (90, 44)):                    # cross lines
    line(0, y, 2 * half, 4, 0, MAGENTA, pitch=270)

# ---------------------------------------------------------------- 3) REAR (yaw 0, max ±100)
# The sky bands from the sides already color the tailgate; here a striped sun comes in the middle.
add(SEMI, 0, HORIZON + 40, 0, BACK, scale=2 * 80 / (0.98 * 230), color=YELLOW)
for y, h in ((HORIZON + 38, 4), (HORIZON + 18, 7)):
    line(0, y, 170, h, BACK, SKY_LOW)
line(0, HORIZON, 200, 4, BACK, NEON)

# ---------------------------------------------------------------- 4) FRONT (yaw 180, max ±118)
rect(-118, 118, 40, 84, FRONT, MAGENTA)                  # bumper

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": "Atlas_8x4_Dump", "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")

