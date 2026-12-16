"""Calibration 2: front/back/top alone (without side strokes) + direction markers."""
import json, os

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


RED, GREEN, BLUE = (255, 0, 0), (0, 255, 0), (0, 0, 255)
# front
rect(0, 200, 0, 180, 400, 400, (0, 255, 255))
rect(-100, 100, 0, 180, 100, 40, RED)
rect(100, 250, 0, 180, 40, 40, GREEN)
# back
rect(0, 200, 0, 0, 400, 400, (255, 0, 255))
rect(-100, 100, 0, 0, 100, 40, RED)
rect(100, 250, 0, 0, 40, 40, GREEN)
# top (roll 0: rectangle width along position-x)
rect(0, 0, 270, 0, 400, 1100, (255, 255, 0))
rect(-60, -300, 270, 0, 100, 40, RED)
rect(60, 300, 270, 0, 40, 40, GREEN)
rect(0, 0, 270, 0, 10, 10, BLUE)
# side: left marker with mirroring (flags 14) to see where the copy ends up
rect(-300, 220, 0, 90, 100, 40, RED, flags=14)
rect(300, 220, 0, 90, 40, 40, GREEN, flags=14)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib2.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": "Atlas_8x4_Dump", "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
