"""Calibration 4: how much do the projections leak?
 a) Side bands (yaw 90, mirrored) ending at different x at the rear -> do they hit the tailgate?
 b) Back bands with different half-widths -> do they hit the side walls?
 c) Front bands with different half-widths -> do they hit the cab sides?
 d) Side bands at different heights (only mid cargo bed) -> which height is the cargo bed floor?
 e) Top markers to calibrate the top view.
"""
import json, os

RECT = "GeomShape_01_002-rectangle"
layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=(255, 255, 255), flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def rect(x0, x1, y0, y1, yaw, color, pitch=0, flags=12):
    w, h = abs(x1 - x0), abs(y1 - y0)
    s = h / 115.0
    add(RECT, (x0 + x1) / 2, (y0 + y1) / 2, pitch, yaw, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


R, G, B, C, M, Y, W, O = (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 0, 255), (255, 255, 0), (255, 255, 255), (255, 128, 0)

# a) side bands ending at x=400/415/425/440 (from x=300), height 140-290
for (xe, c, y0) in ((400, R, 260), (415, G, 225), (425, B, 190), (440, Y, 150)):
    rect(300, xe, y0, y0 + 30, 90, c, flags=14)
# b) back bands with half-width 100/110/118/126
for (hw, c, y0) in ((100, R, 262), (110, G, 228), (118, B, 194), (126, Y, 140)):
    rect(-hw, hw, y0, y0 + 26, 0, c)
# c) front bands with half-width 100/110/118/126
for (hw, c, y0) in ((100, R, 180), (110, G, 140), (118, B, 95), (126, Y, 45)):
    rect(-hw, hw, y0, y0 + 30, 180, c)
# d) side bands at different heights, x 0..250 (mid cargo bed), left side only
for (y0, c) in ((100, R), (115, G), (130, B), (145, C), (160, M), (175, Y), (190, O)):
    rect(0, 250, y0, y0 + 15, 90, c)
# e) top markers (pitch 270, roll 0): 20x20 squares
for (x, y, c) in ((0, 0, W), (50, 200, R), (-50, 200, G), (0, -100, B), (0, 300, M)):
    rect(x - 10, x + 10, y - 10, y + 10, 0, c, pitch=270)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib4.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": "Atlas_8x4_Dump", "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
