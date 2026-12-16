"""Calibration 3: projection depth for front/back/top + orientation of shapes in side view."""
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


WHITE, RED, GREEN, BLUE, CYAN, MAG, YEL = (255,) * 3, (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 0, 255), (255, 255, 0)

# Left side: white base (not mirrored)
rect(0, 170, 0, 90, 1000, 340, WHITE)
# Back: three sizes
rect(0, 150, 0, 0, 260, 30, RED)      # small height -> small depth?
rect(0, 215, 0, 0, 260, 60, GREEN)
rect(0, 280, 0, 0, 260, 20, BLUE)
# Front: three sizes
rect(0, 70, 0, 180, 260, 40, RED)
rect(0, 140, 0, 180, 260, 20, CYAN)
rect(0, 190, 0, 180, 260, 15, MAG)
# Top: narrow stripe along the middle, low (is y=0 the center?) – check how far down it goes on the sides
rect(0, 100, 270, 0, 60, 300, YEL)    # roll 0: width = lateral 60, length 300 (y direction)

# Right side (yaw 270, not mirrored): orientation tests
add("GeomShape_01_012-triangle", 300, 220, 0, 270, roll=0, scale=0.3, color=YEL)
add("GeomShape_01_017-semicircle", 150, 220, 0, 270, roll=0, scale=0.3, color=CYAN)
add("GeomShape_01_013-triangle", 0, 220, 0, 270, roll=0, scale=0.3, color=MAG)
rect(-150, 220, 0, 270, 100, 6, RED, roll=30)
add("Flame_01_Flame01", -300, 220, 0, 270, roll=0, scale=0.4, color=GREEN)
add("GeomShape_01_016-triangle", 300, 160, 0, 270, roll=0, scale=0.2, color=CYAN)

assert len(layers) <= 30, len(layers)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib3.json")
with open(out, "w") as f:
    json.dump({"vehicleKey": "Atlas_8x4_Dump", "decal": {"decalLayers": layers}}, f, separators=(",", ":"))
print(len(layers), "layers ->", out)
