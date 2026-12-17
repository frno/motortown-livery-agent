# Atlas_6x2_Flatbed – coordinates and projections

Measured in the 41shots livery editor (vehicleKey `Atlas_6x2_Flatbed`): 6x2 flatbed truck with a flat-front
cab (grille, two headlights, big bumper), a chrome exhaust stack behind the cab on the right side, and a long
drop-side cargo bed with a flat floor. Units ≈ cm. Measured with `calib/calib1,3,4,5.py` (Dec. 2026, body
`#151515`). Always verify with a render.

## Layer fields

Same as the other vehicles: `decalKey`, `color{r,g,b,a}`, `position{x,y}`, `rotation{pitch,yaw,roll}`,
`decalScale`, `stretch`, `coverage` 1, `flags` 12 (14 = mirror to the opposite side). Later layers draw on top.
Max 30 layers. Rectangle ≈ 230 × 115 per scale.

## Projections

| Surface | pitch | yaw | Position | Status |
|---|---|---|---|---|
| Left side | 0 | 90 | x = -forward, y = height | OK |
| Right side | 0 | 270 | x = +forward, y = height | OK (gridview shows right with the same u numbers as left, u = -forward) |
| Front | 0 | 180 | x = viewer-right, y = height | OK. Paints the whole front face (roof edge, hood panel, grille bars, bumper); headlights, fog lamps and grille slots stay clean. Thin strip on the A-pillars; does not reach the doors or the bed |
| Back | 0 | 0 | x = viewer-right, y = height | Paints the tailgate (y 118..209, x ±112) **and the whole bed side from the rear forward to x≈-190 on both sides (leak)** |
| Top | 270 | 0 | negative y = forward, +x = vehicle's left | OK on bed floor and cab roof |

- **Origin** x=0 is on the bed, ~190 cm behind the cab (left, yaw 90: x = -forward). Painted body extents
  (calib1): front x≈-437 (cab/bumper), bed rear x≈+505, cab roof y≈311, bed side top y≈209.
- **Mirroring (flags 14)** works as on the other vehicles; the front stays in front.
- Fits (calib3, fitstripes): left 1.589 px/cm (±3.6 px), top 1.2247 px/cm (±0.1 px), front 2.727 px/cm
  (±0.8 px), right ≈1.60 px/cm. Heights: bed side y 119 → px 795, 209 → px 653 (1.58 px/cm, y=0 at px 983).

## Sides (yaw 90 coordinates, x = -forward)

| Part | x | y | Note |
|---|---|---|---|
| Cab + front fender + bumper | -437..-190 | 30..311 | Everything paints except glass/lamps. Window y≈213..282 (x≈-420..-330 at the front pillar) is glass |
| Door | ≈ -322..-237 | ≈105..205 | Door handle ≈ x -295, y 143 |
| Wheel arch / fender | -430..-290 | 40..115 | Takes paint, curved |
| **Exhaust stack (right side only)** | forward ≈ +205..+230 | full height | Dark chrome, unpaintable. Keep right-side text at forward ≥ 235 (x ≤ -235 in gridview numbers) |
| **Bed side (drop side)** | **-190..+505** | **119..209** | The big surface: 695 × 90 cm, flat. Vertical posts at x≈-100, +145 and +250 take paint |
| Bed hinges / latches | along y 119..130 | | Grey built-in details, drawn over decals |
| Chassis, tanks, wheels, spare | | < 115 behind the cab | **Unpaintable** |

- Good full-length band: y≈119..205 on the bed, 105..205 on the cab. Left and right are identical apart from
  the exhaust.

## Top (pitch 270)

| Part | y (top) | x | Note |
|---|---|---|---|
| Cab roof | ≈ -413..-243 | ±105 | The roof reads ~25 cm too far forward in the top grid (perspective). The calib c5 marker at y=-300 sits on the roof |
| Bed floor | ≈ -180..+495 | ±111 | Flat, wide bands are fine. Bed-side top rails sit at x ±112..±118 |

- **A top layer wraps down the cab front face** (roof band continues down the windscreen frame, hood panel,
  grille and bumper – seen in c4t and v1).
- **Side layers paint horizontal surfaces too**: side layers whose y range includes the bed floor (y≈119) or
  the roof (y≈311) paint that half (c1: floor orange on the right half, white on the left). Top layers
  drawn after the sides overwrite that.
- With roll 0: width = x (across), length = y (along the truck).

## Recommended layer order

front → back → sides → top → small roof details. Keep back layers in the same colour as the side skirt
(they streak along the whole bed).
