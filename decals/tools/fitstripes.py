"""Finds colored calibration stripes in a screenshot and fits px = P0 + s * cm.

  python fitstripes.py <image.png> cols|rows <color>=<cm>[/<cm2>] ...

cols: the stripes are vertical (position is measured along the image's x-axis).
rows: the stripes are horizontal (position is measured along the image's y-axis).
Color names as in measure.py. If a color is used for two stripes (cm/cm2), the peak that
best fits the linear model from the unambiguous stripes is chosen.
Prints the peaks found per color, and finally P0 (px at cm=0) and s (px per cm).
"""
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from measure import mask_for  # noqa: E402


def peaks(profile, frac=0.35):
    thr = profile.max() * frac
    out, start = [], None
    for i, v in enumerate(profile):
        if v > thr and start is None:
            start = i
        if v <= thr and start is not None:
            seg = profile[start:i]
            out.append((start + (seg * np.arange(len(seg))).sum() / seg.sum(), float(seg.sum())))
            start = None
    return out


def main():
    img, axis, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
    arr = np.asarray(Image.open(img).convert("RGB"))
    found = {}
    for spec in specs:
        name, cms = spec.split("=")
        m = mask_for(arr, name)
        prof = m.sum(axis=0 if axis == "cols" else 1).astype(float)
        if prof.max() == 0:
            print(f"{name}: none")
            continue
        pk = sorted(peaks(prof), key=lambda p: -p[1])[:6]
        print(f"{name} ({cms}): peaks px=" + ", ".join(f"{p:.1f}[{w:.0f}]" for p, w in pk))
        found[name] = ([float(c) for c in cms.split("/")], pk)
    # Unambiguous: one cm value -> strongest peak
    pts = [(cms[0], pk[0][0]) for cms, pk in found.values() if len(cms) == 1]
    if len(pts) >= 2:
        a = np.array(pts)
        s, p0 = np.polyfit(a[:, 0], a[:, 1], 1)
        for cms, pk in found.values():
            if len(cms) > 1:
                for c in cms:
                    pred = p0 + s * c
                    best = min(pk, key=lambda p: abs(p[0] - pred))
                    if abs(best[0] - pred) < 15:
                        pts.append((c, best[0]))
        a = np.array(pts)
        s, p0 = np.polyfit(a[:, 0], a[:, 1], 1)
        res = a[:, 1] - (p0 + s * a[:, 0])
        print(f"\nP0 = {p0:.1f} px (cm=0), s = {s:.4f} px/cm, n={len(a)}, max deviation {np.abs(res).max():.1f} px")
        for c, p in sorted(pts):
            print(f"   cm {c:7.1f} -> px {p:7.1f}  (deviation {p - (p0 + s * c):+.1f})")


if __name__ == "__main__":
    main()
