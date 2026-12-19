"""Shows a 41shots screenshot as a grid in decal coordinates (cm).

  python gridview.py <image.png> <view> --palette "c=#00d6e6,M=#ff2a8a,..." [--dx 10] [--dy 8]
                     [--vehicle Atlas_8x4_Dump|Golima_Semi|Trailer_Tanko40|Longhorn_Rollback_UL|Lamas|Atlas_6x2_Flatbed|
                                Kira_Box]
                     (default: Atlas_8x4_Dump)

view: left | right | front | back | top
  left/right: columns = position x as written for yaw 90 (left side, x = -forward),
              also for right (mirrored decals have the same x numbers). Rows = height y.
  front/back: columns = x (viewer-right), rows = y.
  top:        columns = length-y (negative = forward), rows = sideways x (+ = the truck's left).
The colors in the palette are given as they are in the JSON; lighting differences are handled by comparing
normalized colors (chromaticity) and brightness separately.
'_' = background, '.' = dark (base paint/shadow), '?' = unknown.
"""
import argparse

import numpy as np
from PIL import Image

# px = X0 + sx * u, py = Y0 - sy * v (u = column coordinate, v = row coordinate)
# One calibration per vehicle (measured, see decals/reference/<Vehicle>/COORDINATES.md).
CALS = {
    "Atlas_8x4_Dump": {
        "left":  dict(X0=894, sx=1.684, Y0=956.8, sy=1.684, u=(-470, 450), v=(345, 0)),
        "right": dict(X0=894, sx=-1.684, Y0=956.8, sy=1.684, u=(-470, 450), v=(345, 0)),
        "front": dict(X0=875, sx=3.15, Y0=1220, sy=3.15, u=(-140, 140), v=(340, 0)),
        "back":  dict(X0=875, sx=2.92, Y0=1175, sy=2.92, u=(-140, 140), v=(340, 30)),
        "top":   dict(X0=858.6, sx=-1.3525, Y0=657, sy=1.3525, u=(-480, 460), v=(150, -150)),
    },
    # Golima_Semi (measured with decals/reference/Golima_Semi/calib, Dec. 2026). The views have some
    # perspective: the sides are fitted over hood, cab and sleeper (deviation ≤ ±4 px ≈ 2-3 cm).
    # Front is fitted to the fender fronts (closest to the camera); further back (windshield) the scale is ~1.8.
    # Back: yaw 0 paints nothing on this vehicle, so the back view only shows side/top leakage.
    "Golima_Semi": {
        "left":  dict(X0=1184.4, sx=1.594, Y0=958.9, sy=1.69, u=(-660, 300), v=(360, 0)),
        "right": dict(X0=561.2, sx=-1.594, Y0=958.9, sy=1.69, u=(-660, 300), v=(360, 0)),
        "front": dict(X0=875, sx=3.02, Y0=1189, sy=3.02, u=(-140, 140), v=(300, 0)),
        "back":  dict(X0=875, sx=1.67, Y0=970, sy=1.75, u=(-150, 150), v=(320, 100)),
        "top":   dict(X0=556.2, sx=-1.6165, Y0=643.8, sy=1.62, u=(-660, 300), v=(150, -150)),
    },
    # Trailer_Tanko40 (measured with decals/reference/Trailer_Tanko40/calib, Dec. 2026).
    # Sides: deviation ≤ ±2.3 px (±2 cm). Front/back: measured in the end caps' plane.
    "Trailer_Tanko40": {
        "left":  dict(X0=845.7, sx=1.168, Y0=880.3, sy=1.11, u=(-620, 680), v=(420, 120)),
        "right": dict(X0=903.4, sx=-1.168, Y0=880.3, sy=1.11, u=(-620, 680), v=(420, 120)),
        "front": dict(X0=874.4, sx=2.764, Y0=1215.7, sy=2.747, u=(-130, 130), v=(400, 140)),
        "back":  dict(X0=874.4, sx=2.70, Y0=1205, sy=2.695, u=(-130, 130), v=(400, 140)),
        "top":   dict(X0=903.4, sx=-1.168, Y0=644.1, sy=1.127, u=(-620, 680), v=(130, -130)),
    },
    # Longhorn_Rollback_UL (measured with decals/reference/Longhorn_Rollback_UL/calib, Dec. 2026).
    # Sides: one fit over cab + deck (deviation <= ±5 px ≈ ±4 cm). Top: fitted on the deck plane; the cab
    # roof/hood sit higher and appear ~20-60 px further right (forward). Front: strong perspective, fitted to
    # the bumper/fender plane, valid for y <= ~180 only. Back: rough (only the deck rear edge takes paint).
    "Longhorn_Rollback_UL": {
        "left":  dict(X0=643.4, sx=1.256, Y0=851.2, sy=1.234, u=(-430, 790), v=(330, 0)),
        "right": dict(X0=1107.8, sx=-1.254, Y0=851.2, sy=1.234, u=(-430, 790), v=(330, 0)),
        "front": dict(X0=874.5, sx=3.6, Y0=1223, sy=3.56, u=(-130, 130), v=(200, 30)),
        "back":  dict(X0=875.1, sx=3.09, Y0=1157, sy=3.09, u=(-140, 140), v=(160, 90)),
        "top":   dict(X0=1079.8, sx=-1.1052, Y0=655.3, sy=1.105, u=(-430, 790), v=(140, -140)),
    },
    # Lamas (measured with decals/reference/Lamas/calib, Dec. 2026). Small van, origin mid-body: front nose x=-168,
    # rear x=+175 (yaw 90), roof y~182. Sides: fitted on the door line (deviation <= ~3 px). Front/back: fitted on
    # the bumper/grille plane (front y 75..125 only; the windshield is slanted, so higher up the scale drops to ~3.9).
    # Top: perspective, fitted on the roof plane (approximate; width scale ~4.6, length scale ~4.05).
    "Lamas": {
        "left":  dict(X0=873.4, sx=4.385, Y0=1114.4, sy=4.36, u=(-175, 180), v=(190, 0)),
        "right": dict(X0=875.0, sx=-4.385, Y0=1114.4, sy=4.36, u=(-175, 180), v=(190, 0)),
        "front": dict(X0=874.5, sx=5.38, Y0=1200, sy=5.14, u=(-80, 80), v=(150, 30)),
        "back":  dict(X0=874.5, sx=5.42, Y0=1220, sy=5.38, u=(-80, 80), v=(200, 30)),
        "top":   dict(X0=876.0, sx=-4.05, Y0=636.0, sy=4.17, u=(-175, 180), v=(80, -80)),
    },
    # Atlas_6x2_Flatbed (measured with decals/reference/Atlas_6x2_Flatbed/calib, Dec. 2026). Sides: fitted on
    # stripes (deviation <= 4 px = 2-3 cm), left x=0 at px 847, right forward=0 at px 903. Front: fitted on the
    # grille/bumper plane (y 30..320). Back: only the tailgate (y 118..209) paints. Top: 1.2247 px/cm along the
    # bed; the cab roof reads ~25 cm too far forward (perspective).
    "Atlas_6x2_Flatbed": {
        "left":  dict(X0=847.0, sx=1.59, Y0=983.0, sy=1.58, u=(-470, 520), v=(330, 0)),
        "right": dict(X0=903.0, sx=-1.60, Y0=983.0, sy=1.58, u=(-520, 470), v=(330, 0)),
        "front": dict(X0=874.0, sx=2.727, Y0=1232.0, sy=2.79, u=(-140, 140), v=(320, 30)),
        "back":  dict(X0=876.0, sx=2.79, Y0=1234.0, sy=2.79, u=(-140, 140), v=(215, 110)),
        "top":   dict(X0=896.6, sx=-1.2247, Y0=658.7, sy=1.22, u=(-520, 540), v=(140, -140)),
    },
    # Kira_Box (measured with decals/reference/Kira_Box/calib, Dec. 2026). Cab-over box truck, origin on the box
    # (box x -115..+298 left numbers). Sides: fitted on stripes (deviation <= 4 px = 1.5 cm). Front: strong
    # perspective, fitted on the cab front panel plane (3.42 px/cm, valid y 60..230); the box front face above the
    # cab is ~1.4 m further back (2.46 px/cm, Y0 ~1060 there). Back: rear doors (3.49 px/cm).
    # Top: fitted on the box roof; the cab roof is lower and reads ~50 cm short (perspective).
    "Kira_Box": {
        "left":  dict(X0=862.7, sx=2.592, Y0=1085.2, sy=2.6075, u=(-280, 320), v=(340, 0)),
        "right": dict(X0=883.0, sx=-2.57, Y0=1085.2, sy=2.6075, u=(-280, 320), v=(340, 0)),
        "front": dict(X0=874.5, sx=3.42, Y0=1220.7, sy=3.42, u=(-110, 110), v=(240, 40)),
        "back":  dict(X0=874.5, sx=3.50, Y0=1232.7, sy=3.49, u=(-120, 120), v=(335, 85)),
        "top":   dict(X0=886.4, sx=-2.588, Y0=634.1, sy=2.606, u=(-230, 310), v=(120, -120)),
    },

}


def hex2rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=float)


def classify(px, pal):
    if abs(px[0] - 56) < 6 and abs(px[1] - 56) < 6 and abs(px[2] - 56) < 6:
        return "_"
    m = px.max()
    if m < 34:
        return "."
    best, bd = "?", 1e9
    for ch, rgb in pal:
        rm = rgb.max()
        if rm < 70:          # dark palette colors: compare directly (with brightness factor ~0.7)
            d = np.abs(px - rgb * 0.75).sum() * 2.0
        else:
            d = np.abs(px / m - rgb / rm).sum() * 120 + abs(np.log((m + 1) / (rm * 0.72 + 1))) * 60
        if d < bd:
            best, bd = ch, d
    return best if bd < 90 else "?"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("view", choices=["left", "right", "front", "back", "top"])
    ap.add_argument("--palette", required=True)
    ap.add_argument("--vehicle", default="Atlas_8x4_Dump", choices=CALS.keys())
    ap.add_argument("--dx", type=float, default=10)
    ap.add_argument("--dy", type=float, default=8)
    ap.add_argument("--u", default="")
    ap.add_argument("--v", default="")
    a = ap.parse_args()
    c = CALS[a.vehicle][a.view]
    arr = np.asarray(Image.open(a.image).convert("RGB")).astype(float)
    h, w = arr.shape[:2]
    pal = [(s.split("=")[0], hex2rgb(s.split("=")[1])) for s in a.palette.split(",")]
    u0, u1 = (float(t) for t in a.u.split(",")) if a.u else c["u"]
    v0, v1 = (float(t) for t in a.v.split(",")) if a.v else c["v"]
    us = np.arange(u0, u1 + 0.01, a.dx)
    vstep = -a.dy if v1 < v0 else a.dy
    vs = np.arange(v0, v1 + vstep * 0.01, vstep)
    head = "".join(("|" if int(u) % 100 == 0 else " ") for u in us)
    print("       " + head)
    for v in vs:
        row = []
        for u in us:
            x, y = int(round(c["X0"] + c["sx"] * u)), int(round(c["Y0"] - c["sy"] * v))
            if 1 <= x < w - 1 and 1 <= y < h - 1:
                px = np.median(arr[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3), axis=0)
                row.append(classify(px, pal))
            else:
                row.append(" ")
        print(f"{v:6.0f} " + "".join(row))
    print("       " + "".join(str(int(abs(u)) // 100) if int(u) % 100 == 0 else " " for u in us) + "   (|=every 100 cm, from %d)" % u0)


if __name__ == "__main__":
    main()
