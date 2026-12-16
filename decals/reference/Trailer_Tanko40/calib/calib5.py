"""Calibration 5 (Trailer_Tanko40): do narrower front/back decals leak onto the sides?

calib4 showed that ±200 wide front/back fields paint half the tank side. Here narrower bands are tested:
  front (yaw 180): cyan ±110 (y 300..340), green ±90 (y 230..270), red ±60 (y 160..200)
  back  (yaw 0):   magenta ±110 (y 300..340), yellow ±90 (y 230..270), blue ±60 (y 160..200)
"""
import json, os

VEHICLE = "Trailer_Tanko40"
RECT = "GeomShape_01_002-rectangle"
layers = []


def rect(x0, x1, y0, y1, yaw, c):
    w, h = x1 - x0, y1 - y0
    s = h / 115.0
    layers.append(dict(decalKey=RECT, color=dict(r=c[0], g=c[1], b=c[2], a=255),
                       position=dict(x=(x0 + x1) / 2, y=(y0 + y1) / 2), rotation=dict(pitch=0, yaw=yaw, roll=0),
                       decalScale=round(s, 4), stretch=round(w / (230.0 * s), 4), coverage=1, flags=12))


for hw, y0, c in ((110, 300, (0, 255, 255)), (90, 230, (0, 255, 0)), (60, 160, (255, 0, 0))):
    rect(-hw, hw, y0, y0 + 40, 180, c)
for hw, y0, c in ((110, 300, (255, 0, 255)), (90, 230, (255, 255, 0)), (60, 160, (0, 0, 255))):
    rect(-hw, hw, y0, y0 + 40, 0, c)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib5.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
