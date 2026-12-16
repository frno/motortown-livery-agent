"""Calibration 1 (Trailer_Tanko40): whole surfaces in separate colors + grid on the left side.

Left (yaw 90): white. Right (yaw 270): orange. Front (yaw 180): cyan. Back (yaw 0): magenta.
Top (pitch 270): yellow. Grid on the left side: red vertical lines every 200 cm
(green at x=0), blue horizontal every 50 cm (yellow at y=200).
Trailer er lang, derfor x -800..800.
"""
import json, os

VEHICLE = "Trailer_Tanko40"
RECT = "GeomShape_01_002-rectangle"
layers = []


def add(key, x, y, pitch, yaw, roll=0, scale=0.1, stretch=1.0, color=(255, 255, 255), flags=12):
    layers.append(dict(decalKey=key, color=dict(r=color[0], g=color[1], b=color[2], a=255),
                       position=dict(x=round(x, 2), y=round(y, 2)),
                       rotation=dict(pitch=pitch, yaw=yaw, roll=roll),
                       decalScale=round(scale, 4), stretch=round(stretch, 4), coverage=1, flags=flags))


def rect(x, y, pitch, yaw, w, h, color, roll=0, flags=12):
    """Rectangle w (width in viewer-x) * h (height) in cm."""
    if roll in (90, 270):
        w, h = h, w
    s = h / 115.0
    add(RECT, x, y, pitch, yaw, roll=roll, scale=s, stretch=w / (230.0 * s), color=color, flags=flags)


rect(0, 0, 270, 0, 1800, 340, (255, 255, 0), roll=90)   # top: yellow (roll 90 = along the vehicle)
rect(0, 200, 0, 180, 340, 440, (0, 255, 255))           # front: cyan
rect(0, 200, 0, 0, 340, 440, (255, 0, 255))             # back: magenta
rect(0, 200, 0, 90, 1800, 440, (255, 255, 255))         # left: white
rect(0, 200, 0, 270, 1800, 440, (255, 128, 0))          # right: orange

for x in range(-800, 801, 200):                         # vertical lines, left side
    rect(x, 200, 0, 90, 5, 440, (0, 200, 0) if x == 0 else (230, 0, 0))
for y in range(50, 401, 50):                            # horizontal lines, left side
    rect(0, y, 0, 90, 1800, 4, (240, 200, 0) if y == 200 else (0, 0, 230))

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib1.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": VEHICLE, "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
