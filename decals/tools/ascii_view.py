"""Text-based view of a 41shots screenshot (for agents that cannot see images).

Usage:
  python ascii_view.py <image.png> --palette "K=#0b0b12,C=#00f0ff,M=#ff2a6d" [--cols 175] [--crop x0,y0,x1,y1]
  python ascii_view.py <image.png> --stats          # most common colors in the image

Each cell gets the character of the nearest palette color (otherwise '.' for background if --bg is given,
or '?' if no color is close enough). Used to check that decals end up where they should.
"""
import argparse
from collections import Counter

import numpy as np
from PIL import Image


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--palette", default="")
    ap.add_argument("--cols", type=int, default=175)
    ap.add_argument("--crop", default="")
    ap.add_argument("--maxdist", type=float, default=90.0)
    ap.add_argument("--stats", action="store_true")
    a = ap.parse_args()

    im = Image.open(a.image).convert("RGB")
    if a.crop:
        im = im.crop(tuple(int(v) for v in a.crop.split(",")))
    arr = np.asarray(im).astype(np.int32)

    if a.stats:
        q = (arr // 16) * 16 + 8
        c = Counter(map(tuple, q.reshape(-1, 3)))
        total = arr.shape[0] * arr.shape[1]
        for col, n in c.most_common(25):
            print("#%02x%02x%02x  %5.2f%%" % (*col, 100 * n / total))
        return

    pal = []
    for item in a.palette.split(","):
        ch, hx = item.split("=")
        pal.append((ch, np.array(hex2rgb(hx))))

    h, w = arr.shape[:2]
    cell = w / a.cols
    rows = int(h / (cell * 2))
    out = []
    for r in range(rows):
        line = []
        y0, y1 = int(r * cell * 2), int((r + 1) * cell * 2)
        for c in range(a.cols):
            x0, x1 = int(c * cell), int((c + 1) * cell)
            block = arr[y0:y1, x0:x1].reshape(-1, 3)
            # majority vote among the pixels in the cell
            votes = Counter()
            for px in block[:: max(1, len(block) // 12)]:
                best, bd = "?", a.maxdist
                for ch, rgb in pal:
                    d = float(np.sqrt(((px - rgb) ** 2).sum()))
                    if d < bd:
                        best, bd = ch, d
                votes[best] += 1
            line.append(votes.most_common(1)[0][0])
        out.append("".join(line))
    print("\n".join(out))


if __name__ == "__main__":
    main()
