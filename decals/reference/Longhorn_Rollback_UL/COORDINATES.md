# Longhorn_Rollback_UL – coordinates and projections

Measured in the 41shots livery editor (vehicleKey `Longhorn_Rollback_UL`): 6x4 day-cab rollback tow truck
with a long flatbed, a headache rack with an amber light bar behind the cab, and an underlift at the rear.
Units ≈ cm. Measured with `calib/calib1,3,4,5.py` (Dec. 2026). Always verify with a render.

## Layer fields

Same as the other vehicles: `decalKey`, `color{r,g,b,a}`, `position{x,y}`, `rotation{pitch,yaw,roll}`,
`decalScale`, `stretch`, `coverage` 1, `flags` 12 (14 = mirror to the opposite side). Later layers draw on
top. Max 30 layers. Rectangle ≈ 230 × 115 per scale (20×20 cm markers became ≈20×20 cm).

## Projections

| Surface | pitch | yaw | Position | Status |
|---|---|---|---|---|
| Left side | 0 | 90 | x = -forward, y = height | OK |
| Right side | 0 | 270 | x = +forward, y = height | OK |
| Front | 0 | 180 | x = viewer-right, y = height | OK, but leaks back to the door (see below) |
| Back | 0 | 0 | – | **Useless**: only long streaks along the deck |
| Top | 270 | 0 | negative y = forward, +x = vehicle's left | OK on the deck; perspective offset on the cab |

- **Origin** x=0 is at the front of the flatbed, right behind the headache rack. The cab is at
  negative x (yaw 90), the deck at positive x.
- Extents (yaw 90): front bumper x≈-405, front wheel centre x≈-300, cab rear x≈-90, deck x≈-40..+760.
- **Mirroring (flags 14)** works as on the other vehicles (the front stays in front). The
  `longhorn_rollback_ul_jul` snowflakes land at the same x on both sides (checked with gridview).

## Sides (yaw 90 coordinates, x = -forward)

| Part | x | y | Note |
|---|---|---|---|
| Front bumper (side) | -405..-385 | 30..80 | Narrow |
| Front fender / wheel arch | -400..-280 | 40..110 | Curved, paintable around the wheel |
| Hood side | -395..-250 | 110..~195 | Best surface at the front. Hood top edge slopes from y≈160 (front) to ≈200 (windshield) |
| Hood air intake (dark slot) | ≈ -370..-320 | ≈ 130..175 | **Unpaintable**, diagonal |
| Fender skirt behind the wheel | -250..-220 | 40..110 | Small |
| Door | -260..-100 | 105..195 | Main motif area |
| Door handle | ≈ -180..-165 | 135..145 | **Unpaintable** (calib5 marker there vanished) |
| Side window | -235..-155 | 195..262 | Glass, no decals |
| Cab rear corner | -140..-90 | 105..285 | Paintable up to the roof |
| Cab roof edge | -220..-100 | ≈ 283 | |
| Headache rack posts | -80..-40 | 115..310 | Thin frame. Paintable |
| Light bar (top of rack) | ≈ -80..-40 | 300..315 | Built-in amber, **unpaintable** |
| **Exhaust stack (right side only)** | right x = +95..+120 (forward) | full height | **Unpaintable**, chrome. Keep right-side motifs at forward ≥ 130 or ≤ 90 |
| Deck side strip | -40..+760 | 117..132 | Only 15 cm tall. Tapers at the rear (x>720) |
| Deck marker lights | ≈ 5, 165, 330, 490, 650 | ≈ 125 | Built-in amber dots, drawn over decals |
| Chassis, fuel tank, wheels, underlift | | < 115 behind the cab | **Unpaintable** |

- **Good band along the cab:** y≈110–190 (hood side + door share it). Along the whole truck only the deck
  strip (y 117–132) exists, so a full-length band is at most 15 cm tall.
- The left and right sides are the same except for the exhaust stack on the right.

## Front (yaw 180)

Scale ≈3.6 px/cm at the bumper plane. Valid for y ≤ ~180 (perspective: higher up is further back).

- Grille x ±62, y 80..160: **unpaintable** (dark mesh). Headlights x ±(88..110), y 84..126: unpaintable.
- Bumper face y≈48..72: dark, unpaintable. Its top edge (y≈75..81) and bottom lip (y≈41..48) take paint.
- Paintable: hood nose above the grille (x ±85, y 160..195), fender fronts (x ±(62..118), y 80..150 minus
  the headlights), bumper top edge. Windshield y≈196..234 is glass.
- **Leakage:** a ±200 front field (calib4) also painted the whole hood side, front fender and fender skirt
  back to x≈-250, the A-pillar back to x≈-225, and the hood top + front half of the cab roof back to
  x≈-180 (corrected for the top-view perspective offset). Put front
  layers **before** the side and top layers (they overwrite the leak), or keep them narrow (±60 on the hood
  nose).

## Back (yaw 0)

- A ±200 back field (calib4) painted only long streaks: the deck side strip (x -5..+760, both sides) and
  the grooves in the deck floor. The deck rear edge itself (y≈120..135, x ±120) is a thin sliver.
- The cab rear wall is **not** reached by the back projection. It is painted by the side projections (each
  side paints its half, as on Golima). Tail lights, rear bumper and underlift are unpaintable.
- Don't spend layers on yaw 0.

## Top (pitch 270)

| Part | y (top) | x | Note |
|---|---|---|---|
| Hood | ≈ -405..-280 | ±60 (with fenders ±120) | |
| Cab roof | ≈ -250..-100 | ±90 | |
| Dark panel at the roof rear (glass/hatch) | grid u ≈ -150 (true ≈ -100..-110) | ±45 | **Unpaintable** strip; stayed dark in calib1 |
| Light bar | grid u ≈ -127 | ±75 | Built-in amber, unpaintable |
| Deck floor | ≈ -50..+760 | ±112 | Flat; the largest surface. Wide bands are fine here |

- **Perspective:** the `gridview.py` top view is fitted on the deck plane. Higher surfaces appear shifted
  toward the front in the grid: cab roof ≈ 50 cm (calib5 marker at y=-200 shows at u≈-250), hood ≈ 25 cm.
  Correct for that when you read cab features off the top grid.
- **Top layers wrap onto the hood sides:** a top cross band at y=-300 (±200) painted the hood side from
  y 110 to 200 (calib4). Keep hood bands within ±60 unless you want the wrap.
- With roll 0: width = x (across), length = y (along the truck).

## Side layers paint horizontal surfaces too (important)

The projection is a box: everything inside it gets paint, whatever direction it faces. A side layer whose
height range includes:
- the **deck floor** (y≈117..135) paints the deck floor across its half (edge to centre line). calib5: a
  20×20 square on the deck strip at x=300 left a 20 cm stripe across the left half of the deck.
- the **cab roof** (y≈283) or **hood top** (y≈160..200) paints that half of the roof/hood.

calib1 (tall side fields, y 0..380) painted the whole deck floor, hood and roof: left half white, right half
orange. So deck-strip motifs always also show as stripes across the deck floor. Draw top layers **after**
the side layers if the deck floor or roof must look clean.

## Recommended layer order

front (wide only if before the sides; otherwise ±60) → sides → top (deck floor, roof, hood ±60). No back layers.

## Screenshot scale (41shots, 1750×1308 scene)

| View | px per cm | Origin (px) | Fit quality |
|---|---|---|---|
| Left | 1.256 (x), 1.234 (y) | x=0 at 643.4, y=0 at 851.2 | ±5 px (≈4 cm) over cab + deck |
| Right | 1.254 (x), 1.234 (y) | forward=0 at 1107.8, y=0 at 851.2 | ±3 px |
| Front | 3.6 (x), 3.56 (y) | x=0 at 874.5, y=0 at 1223 | bumper/fender plane, y ≤ 180 |
| Back | 3.09 | x=0 at 875.1, y=0 at 1157 | deck rear edge only |
| Top | 1.105 | y=0 at px-x 1079.8, x=0 at px-y 655.3 | ±0.6 px on the deck; cab offset, see above |

Use `gridview.py ... --vehicle Longhorn_Rollback_UL`.

## Calibration files (`calib/`)

| File | Contents |
|---|---|
| `calib1` | All surfaces in separate colours + grid (100/50 cm) on the left side, x -500..+800 |
| `calib3_*` | Colour-coded lines for scale/origin: `side`, `top`, `topx`, `fb`, `fbh` |
| `calib4_*` | Each projection alone (`front`, `back`, `right` + mirror test, `top`) for leakage |
| `calib5` | 20×20 verification markers (hood, door, cab rear, deck strip, exhaust, roof, deck) |

Render prefixes: `c1`, `c3s`, `c3t`, `c3tx`, `c3fb`, `c3fbh`, `c4f`, `c4b`, `c4r`, `c4t`, `c5` (body `#151515`).
calib2 (markers) was skipped: calib3 gave unambiguous scale and origin, and calib5 verifies them.

