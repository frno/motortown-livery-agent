"""Calibration 5 (Kira_Box): verification markers at known positions (after calib1-4).

20x20 cm squares, checked with gridview.py --vehicle Kira_Box:
  Left (yaw 90, x = -forward): red (-200,120) cab door, green (-240,80) cab front corner low,
        blue (0,200) box middle, yellow (270,300) box rear upper, cyan (-95,315) box front-top corner,
        white (-200,180) door window (expect gone).
  Left band test: orange 400x20 band x -110..290, y 318 (does a side layer that stops at x -110 reach
        the box front face? expect: no).
  Right (yaw 270, x = +forward): magenta (200,120) cab door, white (-200,200) box.
  Top (pitch 270): orange (x=0, y=-160) cab roof, green (x=60, y=200) box roof, red 40x40 (x=-60, y=0).
  Front (yaw 180): blue (x=-60, y=120) cab panel under the windscreen, red (x=0, y=285) box front above cab.
  Back (yaw 0): yellow (x=60, y=200) right rear door.
"""
import json, os

VEHICLE = "Kira_Box"
RECT = "GeomShape_01_002-rectangle"
layers = []


def sq(x, y, pitch, yaw, color, size=20, w=None):
    s = size / 115.0
    w = size if w is None else w
    layers.append(dict(decalKey=RECT, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=x, y=y), rotation=dict(pitch=pitch, yaw=yaw, roll=0),
                       decalScale=round(s, 4), stretch=round(w / (230.0 * s), 4), coverage=1, flags=12))


R, G, B, Y, C, M, O, W = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 128, 0), (255, 255, 255)
sq(90, 318, 0, 90, O, size=20, w=400)          # band test first, markers on top
for x, y, c in ((-200, 120, R), (-240, 80, G), (0, 200, B), (270, 300, Y), (-95, 315, C), (-200, 180, W)):
    sq(x, y, 0, 90, c)
for x, y, c in ((200, 120, M), (-200, 200, W)):
    sq(x, y, 0, 270, c)
sq(0, -160, 270, 0, O)
sq(60, 200, 270, 0, G)
sq(-60, 0, 270, 0, R, size=40)
sq(-60, 120, 0, 180, B)
sq(0, 285, 0, 180, R)
sq(60, 200, 0, 0, Y)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib5.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
