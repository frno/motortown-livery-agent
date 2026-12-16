"""Generates the Christmas livery for Longhorn_Rollback_UL -> longhorn_rollback_ul_jul.json"""
import json, os

WHITE = (245, 245, 245)
GOLD = (255, 196, 40)
GREEN = (18, 110, 45)
DARKGREEN = (10, 75, 30)
BROWN = (95, 55, 25)
RED = (210, 20, 30)

layers = []

def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=scale, stretch=stretch, coverage=1, flags=flags))

def top(key, fwd_y, side_x, **kw):          # seen from above: y negative = forward, x positive = the truck's left side
    add(key, side_x, fwd_y, 270, 0, **kw)

def side(key, fwd, y, which, **kw):          # fwd = distance forward (+ = toward the front bumper)
    if which == "L":
        add(key, -fwd, y, 0, 90, **kw)
    else:
        add(key, fwd, y, 0, 270, **kw)

# --- Christmas tree lying on the cargo bed (tip toward the cab) ---
# Later layers in the list are drawn on top. scale 1 ~ 230 units.
TRI = "GeomShape_01_012-triangle"
top("GeomShape_01_002-rectangle", 600, 0, scale=0.3, color=BROWN)
# roll 180: the tip points forward (roll 0 points backward when seen from above)
top(TRI, 470, 0, roll=180, scale=1.0, color=DARKGREEN)
top(TRI, 330, 0, roll=180, scale=0.85, color=GREEN)
top(TRI, 200, 0, roll=180, scale=0.68, color=GREEN)
top("GeomShape_01_009-star", 105, 0, scale=0.38, color=GOLD)
for (fy, sx, c) in [(240, -30, GOLD), (300, 40, WHITE), (410, -55, RED), (480, 60, GOLD), (545, -75, RED)]:
    top("GeomShape_01_001-circle", fy, sx, scale=0.12, color=c)

# --- Cab sides: a sprinkling of snowflakes toward the front ---
# MIRROR (flags bit 1 = 2): the layer is also drawn mirrored on the opposite side.
# Everything is therefore placed only on the left side (yaw 90) and appears on the right side for free.
MIRROR = 12 | 2
def flake(fwd, y, scale):                     # 3 thin rectangles = 6-armed snowflake
    for r in (0, 60, 120):
        side("GeomShape_01_002-rectangle", fwd, y, "L", roll=r, scale=scale, stretch=0.09, color=WHITE, flags=MIRROR)
flake(175, 152, 0.42)                         # large on the door
flake(320, 172, 0.30)                         # hood side
flake(395, 122, 0.22)                         # at the very front, above the front fender
flake(255, 108, 0.20)                         # small, down by the door/fender
for fwd, y, sc in ((105, 115, 0.09), (365, 205, 0.08)):    # small flakes (6-pointed star)
    side("GeomShape_01_003-star", fwd, y, "L", scale=sc, color=WHITE, flags=MIRROR)
for fwd, y in ((110, 190), (270, 195)):                     # gold glitter
    side("GeomShape_01_021-star", fwd, y, "L", scale=0.1, color=GOLD, flags=MIRROR)

# --- Gift theme: gold ribbon over roof, hood and front + bow on the roof ---
# Rectangle from above: stretch narrows the width (across); length along the truck ~115*scale.
DARKGOLD = (190, 125, 10)
LIGHTGOLD = (255, 214, 70)
ROOF_Y = -210                                   # middle of the roof (seen from above)
top("GeomShape_01_002-rectangle", -320, 0, roll=0, scale=2.4, stretch=0.09, color=GOLD)     # ribbon roof -> nose
for sx, r in ((-24, -40),):                                                                  # tail (mirrored), short to avoid the glass sunroof
    top("GeomShape_01_002-rectangle", ROOF_Y + 22, sx, roll=r, scale=0.42, stretch=0.22, color=DARKGOLD, flags=MIRROR)
for sx, r in ((-34, 30),):                                                                   # loop (mirrored)
    top("GeomShape_01_008-ellipse", ROOF_Y - 4, sx, roll=r, scale=0.27, color=LIGHTGOLD, flags=MIRROR)
top("GeomShape_01_001-circle", ROOF_Y, 0, scale=0.14, color=DARKGOLD)                       # knot

assert len(layers) <= 30, len(layers)
out = {"vehicleKey": "Longhorn_Rollback_UL", "decal": {"decalLayers": layers}}
path = os.path.join(os.path.dirname(__file__), "longhorn_rollback_ul_jul.json")
json.dump(out, open(path, "w"), separators=(",", ":"))
print(f"{len(layers)} layers -> {path}")
