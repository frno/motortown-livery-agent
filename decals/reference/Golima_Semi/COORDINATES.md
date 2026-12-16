# Golima_Semi – coordinates and projections

Measured in the 41shots livery editor (vehicleKey `Golima_Semi`, 6x4 tractor unit with long hood and
sleeper cab, "ZHC" badge). Units ≈ cm. Measured with `calib/calib1-4.py` (Dec. 2026). Always verify
with a render.

## Layer fields

Same as Atlas: `decalKey`, `color{r,g,b,a}`, `position{x,y}`, `rotation{pitch,yaw,roll}`, `decalScale`,
`stretch`, `coverage` 1, `flags` 12 (14 = mirror to the opposite side). Later layers are drawn on top. Max 30 layers.
Rectangle ≈ 230 × 115 per scale (confirmed: 40×40 markers become ≈40×40 cm).

## Projections

| Surface | pitch | yaw | Position | Status |
|---|---|---|---|---|
| Left side | 0 | 90 | x = -forward, y = height | OK |
| Right side | 0 | 270 | x = +forward, y = height | OK |
| Front | 0 | 180 | x = viewer-right (= vehicle's left), y = height | OK, but leaks a lot (see below) |
| Back | 0 | 0 | – | **Paints nothing** on this vehicle |
| Top | 270 | 0 | negative y = forward, +x = vehicle's left | OK |

- **Origin** (x=0) is on the chassis about 1.5 m behind the sleeper cab, not at the middle of the vehicle.
  Almost everything paintable is therefore at **negative x** (yaw 90).
- **Mirroring (flags 14)** works as on Atlas: a left layer at x=-300 ends up on the right side
  at forward=300 (the front stays in front). Cluster rule: left `CL+du`, right `-CL+du`.

## Sides (yaw 90 coordinates, x = -forward)

| Part | x | y | Note |
|---|---|---|---|
| Front bumper | ≈ -640..-615 | 55..100 | Dark, almost unpaintable |
| Front fender (wheel arch) | -620..-470 | 55..130 | Paintable, curved – bands get bent |
| Hood side | -600..-470 | 130..224 | Best surface at the front. Hood top y≈224 |
| "ZHC" badge | ≈ -555..-530 | 160..180 | Built in, painted over |
| Air filter (cylinder) | -470..-420 | 135..225 | **Unpaintable** |
| Underside behind fender | -470..-440 | 60..140 | Narrow surface |
| Cab (door) | -420..-310 | 120..295 | Door handle ≈ x -340, y≈150 |
| Cab window | -400..-330 | 228..272 | Glass – no decals |
| Cab roof | | ≈ 295-300 | |
| Exhaust pipe | -320..-300 | up to ≈350 | **Unpaintable**, separates cab and sleeper |
| Sleeper cab | -300..-150 | 120..320 | Largest surface. Roof y≈320 |
| Sleeper door frame | ≈ -270..-190 | 130..280 | Thin dark frame (not painted) |
| Rear fender pieces | -60..-20 | 55..140 | Small, just in front of the drive axles |
| Fuel tank, battery box, chassis, wheels | | | **Unpaintable** |

Tip: color bands along the whole vehicle should be at y≈130-220 (hood + door + sleeper share this height).
Above y≈224 there is only the cab and sleeper, below y≈120 only the fenders.

## Front (yaw 180), scale ≈3.0 px/cm in the screen plane

- The grille (x ±65, y 95..200) is **unpaintable**, and so in practice is the bumper.
- Paintable front surfaces: fender fronts x ±(90..135), y≈95..140; narrow pillars next to
  the windshield; the hood top edge; the front edge of the cab roof.
- **Leakage:** the front projection paints everything it hits, about 340 cm backward, all the way to the
  front of the sleeper cab. A ±200 field colored the sides of the hood (with black triangles where the surfaces face
  away), the cab sides, the cab roof and the front of the sleeper cab. Front layers should therefore
  **come after the side layers** and be narrow (keep them within ±135 and below y≈145 if only the
  fenders should be hit).

## Back (yaw 0)

- A back projection (±200, y 0..400) gave **no visible paint** anywhere. The back wall of the
  sleeper cab is too far from the rear end of the vehicle.
- The back wall of the sleeper cab (x ±130, y≈115..300, rear window x ±75, y≈205..260) is **painted by
  the side projections**. Each side paints its half, from the edge to the centerline. A side layer
  covering x≈-160..-140 therefore gives horizontal stripes across the back wall (that row in the decal is stretched
  across). This works for bands that wrap around the corner, not for motifs.

## Top (pitch 270)

- Hood y≈-600..-450 (x ±65 in the middle, fenders out to ±110). Cab roof y≈-420..-310 (x ±90).
  Sleeper roof y≈-300..-160 (x ±130).
- The top leaks down onto vertical surfaces that face slightly up, for example the cowl area behind the hood
  (x≈-470..-440 on the side). Narrow bands (x ±30) stay on top.
- Longitudinal bands in the top view: roll 0, width = x (sideways), height = y (along the vehicle). This is the opposite of
  the Atlas floor, where roll 90 was used.

## Recommended layer order

sides → top → front (narrow). Back layers (yaw 0) are wasted on this vehicle.

## Screenshot scale (41shots, 1750×1308 scene)

| View | px per cm | Origin (px) | Note |
|---|---|---|---|
| Left | 1.594 (x), 1.69 (y) | x=0 at 1184, y=0 at 959 | +x = toward the right in the image (backward) |
| Right | 1.594 (x), 1.69 (y) | forward=0 at 561, y=0 at 959 | front on the right |
| Front | ≈3.0 (screen plane) | x=0 at 875, y=0 at ≈1189 | perspective: windshield ≈1.8 |
| Back | ≈1.7 | x=0 at 875 | shows only side leakage |
| Top | 1.6165 (y), 1.62 (x) | position y=0 at px-x 556, x=0 at px-y 644 | front on the right, +x = up in the image |

The camera zooms according to vehicle size, so the scale differs from Atlas. Use
`gridview.py ... --vehicle Golima_Semi`. The sides have some perspective: expected error is ±3 cm.

## Calibration files (`calib/`)

| File | Contents |
|---|---|
| `calib1` | All surfaces in separate colors + grid (100/50 cm) on the left side |
| `calib2` | Front/back/top fields + orientation markers, markers on both sides |
| `calib3_*` | Color-coded lines for scale/origin: `side`, `top`, `topx`, `fb`, `fbh` |
| `calib4_*` | Each projection alone (`front`, `back`, `right` + mirror test, `top`) for leakage |

Render: `powershell -File ../../../tools/render_queue.ps1 <folder> '#151515' a.json:pa b.json:pb`.
Measure: `tools/fitstripes.py`, `blobs.py`, `paintmap.py`, `gridview.py --vehicle Golima_Semi`.
