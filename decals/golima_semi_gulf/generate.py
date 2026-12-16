"""Generates the "GULF RACING" livery for Golima_Semi -> golima_semi_gulf.json

Inspired by the Gulf Oil paint scheme (Ford GT40, Le Mans winner 1968 #9 and 1969 #6, and the Porsche 917K from
the film "Le Mans" with Steve McQueen, 1971):
  - Gulf blue base paint (not a decal) – the base paint does most of the work.
  - Orange speed stripe with navy edge lines along the hood, door and sleeper, slanted leading edge.
  - Orange center stripe over the hood, cab roof and sleeper roof (the GT40 stripe).
  - The Gulf disc (orange circle with a navy ring) on the door, as on real Gulf trucks.
  - White race-number circle with a black "9" (GT40 #9, Le Mans 1968) on the sleeper.

Coordinates (measured, see ../reference/Golima_Semi/COORDINATES.md):
  Sides: yaw 90 = left side, x = -forward. Hood x≈-600..-470, cab -420..-310,
         sleeper -300..-150. Hood top y≈213-224 (a band there colors the whole top).
  Top (pitch 270): y negative = forward. Hood -600..-450, cab roof -420..-310, sleeper -300..-160.
  flags 14 mirrors to the right side with the front still in front.
"""
import json
import math
import os

NAME = "golima_semi_gulf"
VEHICLE = "Golima_Semi"

GULF_BLUE = (142, 195, 230)              # base paint #8EC3E6 (not used as a layer)
ORANGE = (242, 101, 34)                  # #F26522
NAVY = (19, 41, 75)                      # #13294B
WHITE = (245, 246, 242)
BLACK = (18, 18, 18)

RECT = "GeomShape_01_002-rectangle"
CIRCLE = "GeomShape_01_001-circle"       # diameter ≈ 230·scale
NINE = "Numbers_01_002-number_9"

LEFT, RIGHT = 90, 270
MIRROR = 14
layers = []


def add(key, x, y, yaw, roll=0, scale=0.1, stretch=1.0, color=WHITE, flags=12, pitch=0):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=round(roll, 2) % 360),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


BAND_W = 246.0   # measured (freedom250 v2): long, flat bands end up ≈6-7 % longer than 230·scale·stretch


def band(x0, x1, y0, y1, color, yaw=LEFT, flags=MIRROR):
    """Horizontal band x0..x1, y0..y1 (cm)."""
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, yaw, scale=s, stretch=w / (BAND_W * s), color=color, flags=flags)


def disc(x, y, d, color, yaw=LEFT, flags=MIRROR):
    add(CIRCLE, x, y, yaw, scale=d / 230.0, color=color, flags=flags)


# ---------------------------------------------------------------- slanted leading edge
Y0 = 210
SLOPE = 0.6                              # cm backward per cm down
NORM = math.hypot(1.0, SLOPE)


def dx(c, y):
    return c + SLOPE * (Y0 - y)


def diag(c, ytop, ybot, thick, color):
    """Slanted stripe with its leading edge along the slanted line c, `thick` cm wide, lying behind the line."""
    xa, xb = dx(c, ytop), dx(c, ybot)
    length = math.hypot(xb - xa, ybot - ytop)
    ang = math.degrees(math.atan2(ybot - ytop, xb - xa))
    ox, oy = thick / 2 / NORM, thick / 2 * SLOPE / NORM
    s = thick / 115.0
    add(RECT, (xa + xb) / 2 + ox, (ytop + ybot) / 2 + oy, LEFT, roll=ang, scale=s,
        stretch=length / (230.0 * s), color=color, flags=MIRROR)


# ---------------------------------------------------------------- 1) THE SIDE STRIPE
# Navy block (the edge lines) underneath, orange on top, inset 4 cm.
NB = (150, 208)                          # navy outer edge (hood top y≈213)
OR = (154, 204)                          # orange
REAR = -148                              # around the rear corner of the sleeper
C_N = -598                               # leading edge of navy at Y0
C_O = C_N + 4 * NORM

band(dx(C_N, NB[0]), REAR, NB[0], NB[1], NAVY)
diag(C_N, NB[1], NB[0], 30, NAVY)
band(dx(C_O, OR[0]), REAR, OR[0], OR[1], ORANGE)
diag(C_O, OR[1], OR[0], 24, ORANGE)
band(-625, -465, NB[1] + 0.5, 226, GULF_BLUE)          # no spike on the hood top

# ---------------------------------------------------------------- 2) THE GULF DISC ON THE DOOR
DX, DY = -366, 179                       # door x -420..-310, window from y≈228
disc(DX, DY, 84, NAVY)
disc(DX, DY, 70, ORANGE)

# ---------------------------------------------------------------- 3) RACE NUMBER "9" ON THE SLEEPER
# Free zone on both sides: forward ≈247..298 (left: door frame 178..247, right: window 190..241),
# above the stripe (y>208) and below the roof (y<297). v1 was at 224 and disappeared behind the window on the right side.
RX, RY = -273, 253
disc(RX, RY, 46, WHITE)
H = 30                                   # digit height (bbox ≈0.53 of 230·scale)
S = H / (0.53 * 230)
add(NINE, RX, RY, LEFT, scale=S, color=BLACK)          # left: x = -forward
add(NINE, -RX, RY, RIGHT, scale=S, color=BLACK)        # right: x = +forward

# ---------------------------------------------------------------- 4) CENTER STRIPE ON THE TOP (GT40)
TOP = 270
for (y0, y1) in ((-605, -445), (-425, -305), (-300, -150)):
    # roll 0: width = x (across) = 230·scale·stretch, length = y = 115·scale (as in calib3_topx)
    s = (y1 - y0) / 115.0
    add(RECT, 0, (y0 + y1) / 2, 0, scale=s, stretch=34 / (230.0 * s), color=NAVY, pitch=TOP)
    add(RECT, 0, (y0 + y1) / 2, 0, scale=s, stretch=26 / (230.0 * s), color=ORANGE, pitch=TOP)

# ---------------------------------------------------------------- 5) NUMBER DISC ON THE HOOD (GT40 nose)
# Top: y negative = forward, +x = the truck's left. Tested: roll 90 and 270 gave "6" seen from the
# left/front in 3D. Roll 0 gives "9" readable from the left side and from diagonally in front.
HY = -535
add(CIRCLE, 0, HY, 0, scale=50 / 230.0, color=WHITE, pitch=TOP)
NINE_ROLL = 0
add(NINE, 0, HY, 0, roll=NINE_ROLL, scale=32 / (0.53 * 230), color=BLACK, pitch=TOP)

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
