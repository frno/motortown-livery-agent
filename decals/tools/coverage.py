"""Finds holes in a full-coverage livery: areas that are paintable (bright in a calibration render where
everything is painted) but dark (base paint) in the design.

  python coverage.py <calib_prefix> <design_prefix> [--thr 70] [--cell 12]

Example:
  python coverage.py ../reference/Golima_Semi/calib/c1 ../golima_semi_freedom250/preview/v1

For each view (Left/Right/Front/Back/Top) prints the share of paintable pixels that are dark, and
the bounding boxes (px) of the largest holes. Use a dark base paint in the design render.
"""
import argparse

import numpy as np
from PIL import Image

import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from blobs import label  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("calib")
    ap.add_argument("design")
    ap.add_argument("--thr", type=int, default=70, help="brightness below this = unpainted")
    ap.add_argument("--min", type=int, default=150, help="smallest hole (px) to report")
    a = ap.parse_args()
    for v in ("Left", "Right", "Front", "Back", "Top"):
        c = np.asarray(Image.open(f"{a.calib}_{v}.png").convert("RGB")).astype(int)
        d = np.asarray(Image.open(f"{a.design}_{v}.png").convert("RGB")).astype(int)
        bg = (np.abs(c - 56).max(axis=2) < 8)
        paintable = (c.max(axis=2) > 110) & ~bg
        paintable[:60, :] = False          # UI markers at the top
        paintable[-60:, :] = False
        dark = paintable & (d.max(axis=2) < a.thr)
        n, k = int(paintable.sum()), int(dark.sum())
        print(f"{v:5s}: paintable {n:7d} px, unpainted {k:6d} px ({100.0 * k / max(n, 1):.1f} %)")
        holes = sorted((b for b in label(dark) if b[0] >= a.min), key=lambda b: -b[0])[:6]
        for sz, cx, cy, x0, x1, y0, y1 in holes:
            print(f"        hole n={sz:6d} center=({cx:6.0f},{cy:6.0f}) x {x0}..{x1} y {y0}..{y1}")


if __name__ == "__main__":
    main()
