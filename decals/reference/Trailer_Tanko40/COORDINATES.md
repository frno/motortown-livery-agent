# Trailer_Tanko40 – coordinates and projections

Measured in the 41shots livery editor (vehicleKey `Trailer_Tanko40`, shown as "Trailer Tanko40"):
tri-axle semi-trailer with a long cylindrical tank, a catwalk with grates on top, three manholes,
a ladder at the rear and an "scm" cabinet at the front on both sides. Units ≈ cm. Measured with `calib/calib1-5.py`
(Dec. 2026). Always verify with a render.

## Layer fields

Same as Atlas and Golima: `decalKey`, `color{r,g,b,a}`, `position{x,y}`, `rotation{pitch,yaw,roll}`,
`decalScale`, `stretch`, `coverage` 1, `flags` 12 (14 = mirror to the opposite side). Later layers are drawn
on top. Max 30 layers. Rectangle ≈ 230 × 115 per scale.

## Projections

| Surface | pitch | yaw | Position |
|---|---|---|---|
| Left side | 0 | 90 | x = -forward, y = height |
| Right side | 0 | 270 | x = +forward, y = height |
| Front (front end cap) | 0 | 180 | x = viewer-right, y = height |
| Back (rear end cap) | 0 | 0 | x = viewer-right, y = height |
| Top | 270 | 0 | negative y = forward (same numbers as side x), +x = the trailer's left |

- **Origin** x=0 is at the middle of the tank (lengthwise). The tank is almost symmetric about x=0.
- **Mirroring (flags 14)** works: a left layer at x=-400 ends up on the right side at the same
  lengthwise position, with the front still in front. Cluster rule: left `CL+du`, right `-CL+du`.
- The top's y-axis has the same numbers as the sides' x-axis (yaw 90). A motif at x=-300 on the side and
  y=-300 on the top lies at the same lengthwise position.

## The tank (sides, yaw 90 coordinates)

| Part | x | y | Note |
|---|---|---|---|
| Tank body | ≈ -600..+650 | 145..395 | The whole cylinder. The ends are rounded: full height only at x≈-560..+610 |
| Straight, flat middle zone | -560..+600 | 160..380 | Best surface for text and logos |
| "scm" cabinet at the front | -540..-410 | 145..250 | Box with built-in "scm" logo (painted). Bands get bent over the edge |
| Pipe/railing at the rear | +100..+650 | 145..165 | The pipe at the bottom edge casts a shadow. The tank is visible from y≈165 |
| Catwalk supports | each ≈ 235 cm | 390..400 | Small blocks on the top edge |
| Chassis, landing gear, wheels, fenders | | < 145 | **Unpaintable** |

- **Good band along the whole tank:** y≈200–340.
- The tank is round: a side band higher than y≈370 or lower than y≈170 curves in toward
  the top or bottom and looks narrower from the side.

## End caps (front yaw 180 / back yaw 0)

- Circle with radius ≈ 123 cm: x ±123, y ≈ 145..395, center y ≈ 270.
- **Back:** the ladder at x ≈ +47..+90 (full height) is unpaintable and sits in front of the decal. A light bar
  sits above the top. Red/orange lights and the bumper (y < 140) are unpaintable.
- **Front:** nothing is in the way. The whole end cap can be painted.
- **Leakage (calib4/5):** the front/back projection reaches in to the middle of the tank (x=0).
  - Band ±200 wide: paints the entire one half-side (front: right side x -610..0;
    back: left side x 0..+650).
  - Band ±110: still leaks (same half-side).
  - Bands **±90 and narrower stay on the end cap.** Use at most ±90 for motifs on the ends,
    or place the side layers **after** the end layers.

## Top (pitch 270)

| Part | x | y |
|---|---|---|
| Tank top (visible) | ±110 | -600..+650 |
| Center stripe between the grates | ±50 | -600..+650 |
| Catwalk grates (dark, unpaintable) | ±(55..95) | over the whole length |
| Manholes (unpaintable) | ±30 | y ≈ -315, +40, +390 |

- Top bands wider than ≈ ±60 curve down over the sides. A ±200 band colored the sides down to
  y≈270. Narrow bands (±30) stay on top.
- Roll 0: width = x (across), height/length = y (lengthwise).

## Recommended layer order

end caps (max ±90) → sides → top (narrow, between the grates). Side layers after end layers prevent
the end layers from bleeding onto the sides.

## Screenshot scale (41shots, 1750×1308 scene)

| View | px per cm | Origin (px) | Note |
|---|---|---|---|
| Left | 1.168 (x), 1.11 (y) | x=0 at 846, y=0 at 880 | front on the left |
| Right | 1.168 (x), 1.11 (y) | x=0 at 903, y=0 at 880 | front on the right |
| Front | 2.76 | x=0 at 874, y=0 at 1216 | measured in the end cap's plane |
| Back | 2.70 | x=0 at 874, y=0 at 1205 | |
| Top | 1.168 (y), 1.127 (x) | y=0 at px-x 903, x=0 at px-y 644 | front on the right, +x up in the image |

Use `gridview.py ... --vehicle Trailer_Tanko40`. The sides match within ±2 cm.

## Calibration files (`calib/`)

| File | Contents |
|---|---|
| `calib1` | All surfaces in separate colors + grid (200/50 cm) on the left side |
| `calib3_*` | Color-coded lines for scale/origin: `side`, `top`, `topx`, `fb`, `fbh` |
| `calib4_*` | Each projection alone (`front`, `back`, `right` + mirror test, `top`) for leakage |
| `calib5` | Front/back bands with widths ±110/±90/±60: which width leaks onto the sides |

(`calib2` was skipped. The markers from the Golima recipe were not needed, because calib3 gave
unambiguous scale and origin.)
