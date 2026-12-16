"""Finds connected color blobs in a screenshot and prints center/size in pixels.

  python blobs.py <image.png> red green blue ... [--min 30]
"""
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from measure import mask_for  # noqa: E402


def label(mask):
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=np.int32)
    n = 0
    blobs = []
    for y0, x0 in zip(*np.nonzero(mask)):
        if lab[y0, x0]:
            continue
        n += 1
        stack = [(y0, x0)]
        lab[y0, x0] = n
        pts = []
        while stack:
            y, x = stack.pop()
            pts.append((y, x))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < h and 0 <= xx < w and mask[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = n
                    stack.append((yy, xx))
        ys = np.array([p[0] for p in pts])
        xs = np.array([p[1] for p in pts])
        blobs.append((len(pts), xs.mean(), ys.mean(), xs.min(), xs.max(), ys.min(), ys.max()))
    return blobs


def main():
    args = [a for a in sys.argv[2:] if not a.startswith("--")]
    mn = 30
    if "--min" in sys.argv:
        mn = int(sys.argv[sys.argv.index("--min") + 1])
        args = [a for a in args if a != str(mn)]
    arr = np.asarray(Image.open(sys.argv[1]).convert("RGB"))
    for kind in args:
        bl = [b for b in label(mask_for(arr, kind)) if b[0] >= mn]
        bl.sort(key=lambda b: -b[0])
        print(kind)
        for n, cx, cy, x0, x1, y0, y1 in bl[:12]:
            print(f"   n={n:6d} center=({cx:7.1f},{cy:7.1f}) x {x0}..{x1} y {y0}..{y1}")


if __name__ == "__main__":
    main()
