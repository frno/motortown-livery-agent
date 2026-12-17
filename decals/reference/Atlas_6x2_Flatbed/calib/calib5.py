"""Calibration 5 (Atlas_6x2_Flatbed): verification markers at known positions (after calib1-4).

20x20 cm squares, checked with gridview.py --vehicle Atlas_6x2_Flatbed:
  Left (yaw 90, x = -forward): red (-270,160) door, green (-370,160) front fender/door front, blue (-170,240)
        cab rear upper, yellow (100,160) bed side, cyan (400,160) bed side, white (-350,250) door window (expect gone).
  Right (yaw 270, x = +forward): magenta (150,160) door, white (300,160) bed side.
  Top (pitch 270): orange (x=0, y=-300) cab roof, green (x=60, y=300) bed floor, red 40x40 (x=-60, y=100) floor.
  Front (yaw 180): blue (x=-65, y=150) hood panel, red (x=0, y=60) bumper.
  Back (yaw 0): yellow (x=60, y=160) tailgate.
"""
import json, os

VEHICLE = "Atlas_6x2_Flatbed"
RECT = "GeomShape_01_002-rectangle"
layers = []


def sq(x, y, pitch, yaw, color, size=20):
    s = size / 115.0
    layers.append(dict(decalKey=RECT, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=x, y=y), rotation=dict(pitch=pitch, yaw=yaw, roll=0),
                       decalScale=round(s, 4), stretch=round(size / (230.0 * s), 4), coverage=1, flags=12))


R, G, B, Y, C, M, O, W = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 128, 0), (255, 255, 255)
for x, y, c in ((-270, 160, R), (-370, 160, G), (-170, 240, B), (100, 160, Y), (400, 160, C), (-350, 250, W)):
    sq(x, y, 0, 90, c)
for x, y, c in ((150, 160, M), (300, 160, W)):
    sq(x, y, 0, 270, c)
sq(0, -300, 270, 0, O)
sq(60, 300, 270, 0, G)
sq(-60, 100, 270, 0, R, size=40)
sq(-65, 150, 0, 180, B)
sq(0, 60, 0, 180, R)
sq(60, 160, 0, 0, Y)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib5.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
