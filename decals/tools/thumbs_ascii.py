"""Shows decal thumbnails (white on transparent) as ASCII, several side by side.

  python thumbs_ascii.py <glob-pattern> [--w 36] [--per-row 4]
  python thumbs_ascii.py "Flame_01_Flame0*" --stats    # shape statistics only

Statistics: bbox (fraction of 128px), aspect (width/height), fill ratio in bbox.
"""
import argparse
import glob
import os

import numpy as np
from PIL import Image

THUMBS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reference", "decal_catalog", "thumbs")


def load(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im)[..., 3].astype(float) / 255.0
    return a


def stats(a):
    ys, xs = np.nonzero(a > 0.3)
    if len(xs) == 0:
        return "empty"
    h, w = a.shape
    bw, bh = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    fill = (a[ys.min():ys.max() + 1, xs.min():xs.max() + 1] > 0.3).mean()
    return f"bbox {bw/w:.2f}x{bh/h:.2f} aspect {bw/bh:.2f} fill {fill:.2f} cx {((xs.min()+xs.max())/2)/w:.2f} cy {((ys.min()+ys.max())/2)/h:.2f}"


def ascii(a, W):
    h, w = a.shape
    H = max(1, int(W * h / w / 2))
    im = Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    b = np.asarray(im) / 255.0
    chars = " .:#@"
    return ["".join(chars[min(4, int(v * 4.99))] for v in row) for row in b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pattern")
    ap.add_argument("--w", type=int, default=36)
    ap.add_argument("--per-row", type=int, default=4)
    ap.add_argument("--stats", action="store_true")
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(THUMBS, a.pattern + ".png")))
    if a.stats:
        for f in files:
            print(f"{os.path.basename(f)[:-4]:45s} {stats(load(f))}")
        return
    for i in range(0, len(files), a.per_row):
        group = files[i:i + a.per_row]
        arts = [ascii(load(f), a.w) for f in group]
        names = [os.path.basename(f)[:-4][-a.w:] for f in group]
        print("  ".join(n.ljust(a.w) for n in names))
        for r in range(max(len(x) for x in arts)):
            print("  ".join((x[r] if r < len(x) else "").ljust(a.w) for x in arts))
        print()


if __name__ == "__main__":
    main()
