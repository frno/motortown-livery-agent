"""Calibration 4 (Longhorn_Rollback_UL): each projection alone, to see what it paints (leakage/depth).

Copied from Golima_Semi/calib/calib4.py with ranges widened for the flatbed.
  calib4_front.json : front only (yaw 180): cyan field ±200, y 0..400, + red marker (x=80, y=100)
                      and green marker (x=0, y=300) for orientation.
  calib4_back.json  : back only (yaw 0): magenta field ±200, y 0..400, + red (x=80, y=100), green (x=0, y=300).
  calib4_right.json : right side (yaw 270) vertical lines x=-500..800 every 100 (color per x),
                      + mirror test: left layer (yaw 90, flags 14) red 60x30 at x=-300, y=250
                      (check where the copy ends up on the right side).
  calib4_top.json   : top only (pitch 270): narrow band x ±30 along the whole vehicle (yellow) +
                      cross band y=-300 (red) - shows whether the top paints the sides down to the ground.
"""
import json, os

VEHICLE = "Longhorn_Rollback_UL"
RECT = "GeomShape_01_002-rectangle"
HERE = os.path.dirname(os.path.abspath(__file__))
R, G, B, Y, C, M, O, W = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 128, 0), (255, 255, 255)
COLS = [R, G, B, Y, C, M, O, W]


def make():
    layers = []

    def rect(x, y, pitch, yaw, w, h, color, flags=12):
        s = h / 115.0
        layers.append(dict(decalKey=RECT, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                           position=dict(x=x, y=y), rotation=dict(pitch=pitch, yaw=yaw, roll=0),
                           decalScale=round(s, 4), stretch=round(w / (230.0 * s), 4), coverage=1, flags=flags))
    return layers, rect


def save(name, layers):
    assert len(layers) <= 30, (name, len(layers))
    with open(os.path.join(HERE, name), "w") as f:
        json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
    print(f"{len(layers)} layers -> {name}")


for name, yaw, col in (("calib4_front.json", 180, C), ("calib4_back.json", 0, M)):
    L, rect = make()
    rect(0, 200, 0, yaw, 400, 400, col)
    rect(80, 100, 0, yaw, 30, 30, R)
    rect(0, 300, 0, yaw, 30, 30, G)
    save(name, L)

L, rect = make()
for i, x in enumerate(range(-500, 801, 100)):
    rect(x, 200, 0, 270, 5, 420, COLS[i % 8])
rect(-300, 250, 0, 90, 60, 30, R, flags=14)
save("calib4_right.json", L)

L, rect = make()
rect(0, 150, 270, 0, 60, 1500, Y)
rect(0, -300, 270, 0, 400, 20, R)
save("calib4_top.json", L)
