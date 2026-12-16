"""Calibration 3 (Trailer_Tanko40): color-coded lines to measure scale and origin per view.

Color order (repeats every 8th line): R G B Y C M O W.
  calib3_side.json : left (yaw 90) vertical lines x=-700..700 every 100,
                     right (yaw 270) horizontal lines y=50..400 every 50.
  calib3_top.json  : top (pitch 270) cross lines y=-700..700 every 100.
  calib3_topx.json : top longitudinal lines x=-150..150 every 50.
  calib3_fb.json   : front (yaw 180) and back (yaw 0) vertical lines x=-150..150 every 50.
  calib3_fbh.json  : front and back horizontal lines y=25..375 every 50.
"""
import json, os

VEHICLE = "Trailer_Tanko40"
RECT = "GeomShape_01_002-rectangle"
HERE = os.path.dirname(os.path.abspath(__file__))

R, G, B, Y, C, M, O, W = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 128, 0), (255, 255, 255)
COLS = [R, G, B, Y, C, M, O, W]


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


# --- sides
L, rect = make()
for i, x in enumerate(range(-700, 701, 100)):
    rect(x, 200, 0, 90, 5, 440, COLS[i % 8])
for i, y in enumerate(range(50, 401, 50)):
    rect(0, y, 0, 270, 1800, 5, COLS[i % 8])
save("calib3_side.json", L)

# --- top, cross lines (roll 0: width w along position-x = sideways)
L, rect = make()
for i, y in enumerate(range(-700, 701, 100)):
    rect(0, y, 270, 0, 400, 6, COLS[i % 8])
save("calib3_top.json", L)

# --- top, longitudinal lines
L, rect = make()
for i, x in enumerate(range(-150, 151, 50)):
    rect(x, 0, 270, 0, 6, 1800, COLS[i % 8])
save("calib3_topx.json", L)

# --- front/back vertical lines
L, rect = make()
for i, x in enumerate(range(-150, 151, 50)):
    rect(x, 200, 0, 180, 5, 440, COLS[i % 8])
    rect(x, 200, 0, 0, 5, 440, COLS[i % 8])
save("calib3_fb.json", L)

# --- front/back horizontal lines
L, rect = make()
for i, y in enumerate(range(25, 376, 50)):
    rect(0, y, 0, 180, 400, 5, COLS[i % 8])
    rect(0, y, 0, 0, 400, 5, COLS[i % 8])
save("calib3_fbh.json", L)
