"""Calibration 2 (Golima_Semi): front/back/top alone + colored markers to find origin and scale.

Front (yaw 180): cyan field + red (-100,100) and green (100,250).
Back (yaw 0): magenta field + red (-50,250) and green (50,300).
Top (pitch 270): yellow field + red (-60,-300), green (60,300), blue (0,0).
Left (yaw 90, not mirrored): 25x25 squares at y=200 for x=-400..400 (colors R G B W O R G B W).
Right (yaw 270, not mirrored): 25x25 squares at y=260 for x=-300 (R), 0 (G), 300 (B).
"""
import json, os

VEHICLE = "Golima_Semi"
RECT = "GeomShape_01_002-rectangle"
layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=(255, 255, 255), flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def rect(x, y, pitch, yaw, w, h, color, roll=0, flags=12):
    s = h / 115.0
    add(RECT, x, y, pitch, yaw, roll=roll, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


R, G, B, C, M, Y, W, O = (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 0, 255), (255, 255, 0), (255, 255, 255), (255, 128, 0)
# front
rect(0, 200, 0, 180, 400, 400, C)
rect(-100, 100, 0, 180, 40, 40, R)
rect(100, 250, 0, 180, 40, 40, G)
# back
rect(0, 200, 0, 0, 400, 400, M)
rect(-50, 250, 0, 0, 40, 40, R)
rect(50, 300, 0, 0, 40, 40, G)
# top (roll 0: width along position-x)
rect(0, 0, 270, 0, 400, 1200, Y)
rect(-60, -300, 270, 0, 40, 40, R)
rect(60, 300, 270, 0, 40, 40, G)
rect(0, 0, 270, 0, 40, 40, B)
# left side: markers along y=200
for x, c in zip(range(-400, 401, 100), (R, G, B, W, O, R, G, B, W)):
    rect(x, 200, 0, 90, 25, 25, c)
# right side: markers along y=260
for x, c in ((-300, R), (0, G), (300, B)):
    rect(x, 260, 0, 270, 25, 25, c)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib2.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
