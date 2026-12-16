"""Measures where a color ends up in a 41shots screenshot (for calibration without seeing the image).

  python measure.py <image.png> <name>=<hue-criterion> ...
  Criteria: red, green, blue, yellow, cyan, magenta, orange, white

Prints column/row intervals (pixels) where the color dominates, and the bounding box.
"""
import sys
import numpy as np
from PIL import Image


def mask_for(arr, kind):
    r, g, b = arr[..., 0].astype(int), arr[..., 1].astype(int), arr[..., 2].astype(int)
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    sat = mx - mn
    if kind == "white":
        return (mn > 150) & (sat < 30)
    s = sat > 60
    if kind == "red":
        return s & (r > 120) & (g < r * 0.35) & (b < r * 0.35)
    if kind == "green":
        return s & (g > 100) & (r < g * 0.5) & (b < g * 0.5)
    if kind == "blue":
        return s & (b > 100) & (r < b * 0.4) & (g < b * 0.4)
    if kind == "yellow":
        return s & (r > 120) & (g > r * 0.7) & (b < r * 0.35)
    if kind == "orange":
        return s & (r > 140) & (g > r * 0.35) & (g < r * 0.7) & (b < r * 0.3)
    if kind == "cyan":
        return s & (g > 100) & (b > 100) & (r < g * 0.4)
    if kind == "magenta":
        return s & (r > 100) & (b > 100) & (g < r * 0.4)
    raise SystemExit("unknown " + kind)


def runs(v, thr):
    out, start = [], None
    for i, on in enumerate(v > thr):
        if on and start is None:
            start = i
        if not on and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(v) - 1))
    return out


def main():
    arr = np.asarray(Image.open(sys.argv[1]).convert("RGB"))
    for spec in sys.argv[2:]:
        kind = spec
        m = mask_for(arr, kind)
        n = int(m.sum())
        if n == 0:
            print(f"{kind}: none")
            continue
        ys, xs = np.nonzero(m)
        print(f"{kind}: {n}px bbox x {xs.min()}..{xs.max()} y {ys.min()}..{ys.max()}")
        col = m.sum(axis=0)
        row = m.sum(axis=1)
        print("  columns (>=40% of max):", [((a + b) // 2, b - a + 1) for a, b in runs(col, col.max() * 0.4)][:40])
        print("  rows    (>=40% of max):", [((a + b) // 2, b - a + 1) for a, b in runs(row, row.max() * 0.4)][:40])


if __name__ == "__main__":
    main()
