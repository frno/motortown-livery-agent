"""Generates AC/DC v3 for Golima_Semi -> golima_semi_acdc_v3.json

Why v3: v2 had the right letters (cropped word decals + ring) but the bolt (bar + isosceles triangle) looked
nothing like lightning. Research (all sheets in ../reference/decal_catalog/sheets): the game has NO lightning
bolt decal; RPG_01_040..045 "lightning" are purple swirls. So v3 draws the bolt as an exact POLYGON:
  polygon (6 vertices, Z-shaped zig-zag) -> fan of 4 triangles -> each triangle = 2 right triangles
  (GeomShape_01_016-triangle, right angle at bottom-left of its bbox) split along the altitude to the longest edge.
That gives a sharp, correctly slanted bolt with no bar/triangle overlap artifacts. Bolt and letters are white like the logo (red on the black base was too dim).

Letters are unchanged from v2: A = Recycling_Recycle_25 (GU-JWA) with a base-colour square over "GU-JW";
D = Recycling_Recycle_23 (DISTRICT) with a square over "ISTRICT"; C = GeomShape_01_023-ring at roll 90.
On BOTH sides +x is the viewer's right, so the same layout is used on both sides (different centre x).
"""
import json
import math
import os

NAME = "golima_semi_acdc_v3"
VEHICLE = "Golima_Semi"

WHITE = (242, 242, 242)
BLACK = (10, 10, 12)                     # = base paint
RED = (214, 24, 32)

WORD_A = "Recycling_Recycle_25"
WORD_D = "Recycling_Recycle_23"
SQUARE = "GeomShape_01_011-square"
RING = "GeomShape_01_023-ring"
RTRI = "GeomShape_01_016-triangle"       # right angle bottom-left; bbox 104 x 125 px of 128 (230*scale wide)

K = 0.85                                 # size factor relative to the user's original layout
GAP = 48.0                               # extra cm (before K) between 2nd C and D for the bolt
SRC_CENTER = 240.0
Y = 215.0                                # height of the text row
CENTERS = {270: 232.0, 90: -226.0}       # yaw -> centre x on the sleeper

LAYOUT = [
    (WORD_A, 159.617, 0, 0.43478, 1.0, WHITE, False),
    (SQUARE, 148.535, 0, 0.09639, 3.65, BLACK, False),
    (RING, 220.0, 90, 0.08765, 0.909, WHITE, False),
    (WORD_D, 300.253, 0, 0.46784, 1.0, WHITE, True),
    (SQUARE, 310.565, 0, 0.09639, 3.958, BLACK, True),
    (RING, 269.406, 90, 0.08765, 0.909, WHITE, True),
]
BOLT_X = 242.0
BOLT_DX = {270: 0.0, 90: -9.0}
BOLT_H = 54.0                            # bolt height in cm

# Bolt polygon in a unit box (u right, v up), 6 vertices, drawn as a fan from V6.
BOLT = [(0.40, 1.00), (0.80, 1.00), (0.60, 0.52), (0.86, 0.52), (0.16, 0.00), (0.28, 0.46)]
FAN = [(5, 0, 1), (5, 1, 2), (5, 2, 3), (5, 3, 4)]

layers = []


def add(key, x, y, yaw, roll, scale, stretch, color):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 3), y=round(y, 3)),
                       rotation=dict(pitch=0, yaw=yaw, roll=round(roll, 3) % 360),
                       decalScale=round(scale, 5), stretch=round(stretch, 4), coverage=1, flags=12))


def rtri(R, A, B, color, yaw):
    """Right triangle with the right angle at R and leg ends A, B (all in cm)."""
    ax, ay = A[0] - R[0], A[1] - R[1]
    bx, by = B[0] - R[0], B[1] - R[1]
    if ax * by - ay * bx < 0:            # decal is counter-clockwise: leg 1 (x) then leg 2 (y)
        ax, ay, bx, by = bx, by, ax, ay
    l1, l2 = math.hypot(ax, ay), math.hypot(bx, by)
    if l1 < 0.5 or l2 < 0.5:
        return
    roll = math.atan2(ay, ax)
    cx = R[0] + math.cos(roll) * l1 / 2 - math.sin(roll) * l2 / 2
    cy = R[1] + math.sin(roll) * l1 / 2 + math.cos(roll) * l2 / 2
    s = l2 / (125.0 / 128.0 * 230.0)
    st = l1 / ((104.0 / 128.0) * 230.0 * s)
    add(RTRI, cx, cy, yaw, math.degrees(roll), s, st, color)


def tri3(p, q, r, color, yaw):
    """Any triangle = 2 right triangles split by the altitude onto the longest edge."""
    pts = [p, q, r]
    edges = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    u, v, w = max(edges, key=lambda e: math.dist(pts[e[0]], pts[e[1]]))
    U, V, W = pts[u], pts[v], pts[w]
    dx, dy = V[0] - U[0], V[1] - U[1]
    t = ((W[0] - U[0]) * dx + (W[1] - U[1]) * dy) / (dx * dx + dy * dy)
    F = (U[0] + t * dx, U[1] + t * dy)
    rtri(F, U, W, color, yaw)
    rtri(F, V, W, color, yaw)


def bolt(cx, y0, H, color, yaw):
    pts = [(cx + (u - 0.5) * H, y0 + v * H) for u, v in BOLT]
    for a, b, c in FAN:
        tri3(pts[a], pts[b], pts[c], color, yaw)


def side(yaw):
    c = CENTERS[yaw]

    def X(x):
        return c + (x - SRC_CENTER - GAP / 2) * K

    for key, x, roll, s, st, col, shifted in LAYOUT:
        add(key, X(x + (GAP if shifted else 0.0)), Y, yaw, roll, s * K, st, col)
    bolt(X(BOLT_X + GAP / 2) + BOLT_DX[yaw], Y - BOLT_H / 2, BOLT_H, WHITE, yaw)


side(270)    # right side
side(90)     # left side

assert len(layers) <= 30, f"too many layers: {len(layers)}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(f"{len(layers)} layers -> {out}")
