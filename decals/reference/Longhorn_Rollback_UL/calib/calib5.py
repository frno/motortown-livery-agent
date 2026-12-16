"""Calibration 5 (Longhorn_Rollback_UL): verification markers at known positions (after calib1-4).

20x20 cm squares, checked with gridview.py --vehicle Longhorn_Rollback_UL:
  Left (yaw 90, x = -forward): red (-350,150) hood side, green (-175,135) door, blue (-130,180) cab rear,
        yellow (300,125) deck side strip, cyan (600,125) deck side strip.
  Right (yaw 270, x = +forward): magenta (105,180) where the exhaust stack is expected (should be missing),
        white (175,150) door.
  Top (pitch 270): orange (x=0, y=-200) cab roof, green (x=60, y=400) deck.
The yellow/cyan deck-strip squares also test whether side layers paint the deck top (expect a smear across
the left half of the deck in the Top view at u≈300 and u≈600).
"""
import json, os

VEHICLE = "Longhorn_Rollback_UL"
RECT = "GeomShape_01_002-rectangle"
layers = []


def sq(x, y, pitch, yaw, color, size=20):
    s = size / 115.0
    layers.append(dict(decalKey=RECT, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=x, y=y), rotation=dict(pitch=pitch, yaw=yaw, roll=0),
                       decalScale=round(s, 4), stretch=round(size / (230.0 * s), 4), coverage=1, flags=12))


R, G, B, Y, C, M, O, W = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 128, 0), (255, 255, 255)
for x, y, c in ((-350, 150, R), (-175, 135, G), (-130, 180, B), (300, 125, Y), (600, 125, C)):
    sq(x, y, 0, 90, c)
for x, y, c in ((105, 180, M), (175, 150, W)):
    sq(x, y, 0, 270, c)
sq(0, -200, 270, 0, O)
sq(60, 400, 270, 0, G)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib5.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
