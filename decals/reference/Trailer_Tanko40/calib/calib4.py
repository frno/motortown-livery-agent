"""Calibration 4 (Trailer_Tanko40): each projection alone, to see what it paints (leakage/depth).

  calib4_front.json : front only (yaw 180): cyan field ±200, y 0..440, + red marker (x=80, y=150)
                      and green marker (x=0, y=300) for orientation.
  calib4_back.json  : back only (yaw 0): magenta field ±200, y 0..440, + red (x=80, y=150), green (x=0, y=300).
  calib4_right.json : right side (yaw 270) vertical lines x=-600..600 every 200 (R G B Y C M O),
                      + mirror test: left layer (yaw 90, flags 14) red 60x30 at x=-400, y=300.
  calib4_top.json   : top only (pitch 270): narrow band x ±30 along the whole tank (yellow) +
                      cross band y=-500 (red) – shows how far down the sides the top paints.
"""
import json, os

VEHICLE = "Trailer_Tanko40"
RECT = "GeomShape_01_002-rectangle"
HERE = os.path.dirname(os.path.abspath(__file__))
R, G, B, Y, C, M, O, W = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 128, 0), (255, 255, 255)
COLS = [R, G, B, Y, C, M, O]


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
    rect(0, 220, 0, yaw, 400, 440, col)
    rect(80, 150, 0, yaw, 30, 30, R)
    rect(0, 300, 0, yaw, 30, 30, G)
    save(name, L)

L, rect = make()
for i, x in enumerate(range(-600, 601, 200)):
    rect(x, 220, 0, 270, 5, 440, COLS[i])
rect(-400, 300, 0, 90, 60, 30, R, flags=14)
save("calib4_right.json", L)

L, rect = make()
rect(0, 0, 270, 0, 60, 1800, Y)
rect(0, -500, 270, 0, 400, 20, R)
save("calib4_top.json", L)
