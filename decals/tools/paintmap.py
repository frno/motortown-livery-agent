"""Paintmap: which areas of a view take decal paint (in cm coordinates).

  python paintmap.py <image.png> --x0PX 894 --y0PX 957 --ppc 1.684 [--flipx] [--step 20]

Assumes the decal color is bright/saturated and that the body is almost black and the background #383838.
Prints, for each x (cm), the y intervals (cm) that are painted.
"""
import argparse
import numpy as np
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--x0PX", type=float, required=True)   # px for x=0 cm
    ap.add_argument("--y0PX", type=float, required=True)   # px for y=0 cm (the ground)
    ap.add_argument("--ppc", type=float, required=True)    # px per cm
    ap.add_argument("--flipx", action="store_true")
    ap.add_argument("--step", type=int, default=20)
    ap.add_argument("--xmin", type=int, default=-460)
    ap.add_argument("--xmax", type=int, default=460)
    ap.add_argument("--axis", default="x", help="x: columns (vertical cuts), y: rows")
    a = ap.parse_args()

    arr = np.asarray(Image.open(a.image).convert("RGB")).astype(int)
    lum = arr.max(axis=2)
    painted = lum > 75            # decal (bright) – background ~56, body ~20-40
    h, w = painted.shape

    def px_of_x(xc):
        return a.x0PX + (-xc if a.flipx else xc) * a.ppc

    def cm_of_py(py):
        return (a.y0PX - py) / a.ppc

    if a.axis == "x":
        for xc in range(a.xmin, a.xmax + 1, a.step):
            px = int(round(px_of_x(xc)))
            if px < 0 or px >= w:
                continue
            col = painted[:, max(0, px - 1):px + 2].any(axis=1)
            runs, start = [], None
            for py in range(h):
                if col[py] and start is None:
                    start = py
                if not col[py] and start is not None:
                    if py - start > 3:
                        runs.append((round(cm_of_py(py - 1)), round(cm_of_py(start))))
                    start = None
            print(f"x={xc:5d}: " + "  ".join(f"{lo}..{hi}" for lo, hi in runs))
    else:
        for yc in range(0, 360, a.step):
            py = int(round(a.y0PX - yc * a.ppc))
            if py < 0 or py >= h:
                continue
            row = painted[max(0, py - 1):py + 2, :].any(axis=0)
            runs, start = [], None
            for px in range(w):
                if row[px] and start is None:
                    start = px
                if not row[px] and start is not None:
                    if px - start > 3:
                        x1 = (start - a.x0PX) / a.ppc
                        x2 = (px - 1 - a.x0PX) / a.ppc
                        if a.flipx:
                            x1, x2 = -x2, -x1
                        runs.append((round(x1), round(x2)))
                    start = None
            print(f"y={yc:4d}: " + "  ".join(f"{lo}..{hi}" for lo, hi in runs))


if __name__ == "__main__":
    main()
