"""Generates the cyberpunk livery "OEDO LOGISTICS" for Atlas_8x4_Dump -> atlas_8x4_dump_cyberpunk.json"""
import json, os

BASE = "#0b0b12"                 # base paint in the game
CYAN = (0, 240, 255)
MAGENTA = (255, 42, 109)
YELLOW = (249, 240, 2)
WHITE = (232, 232, 245)

RECT = "GeomShape_01_002-rectangle"
OEDO = "Recycling_Recycle_36"
LOGISTICS = "Recycling_Recycle_41"
EXPORT = "Recycling_Recycle_44"
CHEVRON = "Arrows_Chevron_01"
N20 = "Numbers_01_016-number_20"
N77 = "Numbers_01_078-77"

layers = []

def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=scale, stretch=stretch, coverage=1, flags=flags))

MIRROR = 12 | 2                  # symmetric shapes are drawn on both sides from one layer

# Sides: x = viewer coordinate. Left side yaw 90: +x = backward.
# Right side yaw 270: +x = forward. Text therefore needs separate layers per side.
def band(key, cx, y, length, thick, color, **kw):
    s = thick / 115.0
    add(key, cx, y, 0, 90, scale=s, stretch=length / (230.0 * s), color=color, flags=MIRROR, **kw)

def text_pair(key, cl, du, y, scale, color):
    """cl = center of the cluster from the rear end, du = offset in the reading direction."""
    add(key, cl + du, y, 0, 90, scale=scale, color=color)     # left side
    add(key, -cl + du, y, 0, 270, scale=scale, color=color)   # right side (same reading order)

# --- Long neon lines along the whole trailer ---
band(RECT, -17, 140, 845, 7, MAGENTA)                 # lower magenta line: cab + box
band(RECT, 97, 282, 605, 7, CYAN)                    # cyan edge line at the top of the box
band(RECT, -327, 203, 225, 6, CYAN)                   # cyan line under the cab window

# --- Speed streaks at the front of the box (thin slanted rectangles) ---
for u, c in ((-135, CYAN), (-110, MAGENTA)):
    add(RECT, u, 210, 0, 90, roll=70, scale=0.12, stretch=5.0, color=c, flags=MIRROR)

# --- The name: OEDO (with magenta glitch shadow), LOGISTICS, eXport ---
CL = 100
text_pair(OEDO, CL, -30 + 4, 235, 0.8, MAGENTA)       # shadow first (drawn underneath)
text_pair(OEDO, CL, -30, 238, 0.8, CYAN)
text_pair(LOGISTICS, CL, -30, 186, 0.8, WHITE)
text_pair(EXPORT, CL, 125, 186, 0.4, MAGENTA)

# --- Yellow chevrons at the rear of the box, pointing forward ---
add(CHEVRON, 335, 215, 0, 90, roll=270, scale=0.42, color=YELLOW, flags=MIRROR)

# --- Ring emblem on the cab door (mirrored to both sides) ---
add("GeomShape_01_007-ring", -375, 172, 0, 90, scale=0.24, color=MAGENTA, flags=MIRROR)

# --- Fleet number 2077 on the cab door ---
add(N20, -300, 172, 0, 90, scale=0.12, color=YELLOW)
add(N77, -270, 172, 0, 90, scale=0.12, color=YELLOW)
add(N20, 270, 172, 0, 270, scale=0.12, color=YELLOW)
add(N77, 300, 172, 0, 270, scale=0.12, color=YELLOW)

# --- Bottom of the box (seen from above, pitch 270): two neon lines along the whole floor ---
# From above: y negative = forward (positive = backward), +x = the driver's left side. roll 90 = along the vehicle.
# The lines stop before the tailgate (y > ~400), otherwise they leak down the gate.
for x, c in ((55, MAGENTA), (-55, CYAN)):
    add(RECT, x, 105, 270, 0, roll=90, scale=0.07, stretch=29.2, color=c)
add(OEDO, 0, 190, 270, 0, roll=0, scale=0.9, color=CYAN)   # OEDO on the floor (visible when tipping)

# --- Front (yaw 180, pitch 0): y ~ height, x ~ sideways ---
add(RECT, 0, 190, 0, 180, scale=0.05, stretch=18.7, color=CYAN)       # top of the front
add(RECT, 0, 137, 0, 180, scale=0.07, stretch=12.4, color=MAGENTA)    # grille
add(OEDO, -52, 62, 0, 180, scale=0.2, color=CYAN)                    # bumper
add(EXPORT, 55, 62, 0, 180, scale=0.2, color=YELLOW)

# --- Tailgate (yaw 0): stay clear of the dark fields at x ±77..102, y 175..230 ---
add(OEDO, 0, 252, 0, 0, scale=0.6, color=CYAN)
add(LOGISTICS, 0, 205, 0, 0, scale=0.6, color=WHITE)
add(RECT, 0, 150, 0, 0, scale=0.07, stretch=13.0, color=MAGENTA)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "atlas_8x4_dump_cyberpunk.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": "Atlas_8x4_Dump", "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
