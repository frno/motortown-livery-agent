# Kira_Box – coordinates and projections

Measured in the 41shots livery editor (vehicleKey `Kira_Box`; the other Kira variants are `Kira_Flatbed`,
`Kira_Tanker`, `Kira_Van`, `Kira_RollbackTow`): a 2-axle cab-over truck (flat front, high windscreen, door
mirrors) with a tall rectangular box body and two rear doors. Units ≈ cm. Measured with `calib/calib1,3,4,5.py`
(Dec. 2026, body `#151515`). Always verify with a render.

## Layer fields

Same as the other vehicles: `decalKey`, `color{r,g,b,a}`, `position{x,y}`, `rotation{pitch,yaw,roll}`,
`decalScale`, `stretch`, `coverage` 1, `flags` 12 (14 = mirror to the opposite side). Later layers draw on top.
Max 30 layers. Rectangle ≈ 230 × 115 per scale.

## Projections

| Surface | pitch | yaw | Position | Status |
|---|---|---|---|---|
| Left side | 0 | 90 | x = -forward, y = height | OK |
| Right side | 0 | 270 | x = +forward, y = height | OK (gridview shows right with the same u numbers as left, u = -forward) |
| Front | 0 | 180 | x = viewer-right, y = height | Paints the cab front panel (y ≈ 95..160), the A-pillars/windscreen frame, the cab roof visor **and the box front face above the cab (y ≈ 235..330)**. Also wraps a little onto the cab side corners and fender fronts. Grille, lamps and bumper stay clean |
| Back | 0 | 0 | x = viewer-right, y = height | Paints the two rear doors (x ±110, y ≈ 95..327). **No leak onto the sides** (c4b) |
| Top | 270 | 0 | negative y = forward, +x = vehicle's left | Box roof and cab roof. A top band wraps down the box front face and the cab front (c4t) |

- **Origin** x=0 is on the box, ~115 cm behind its front wall. Painted extents (left, yaw 90): cab front
  x≈-268, cab rear / box front x≈-115, box rear x≈+298. Box roof y≈330, cab roof y≈235.
- **Mirroring (flags 14)** works as on the other vehicles; the front stays in front (c4r).
- Fits (calib3, fitstripes): left 2.592 px/cm (±3.9 px), right 2.570 px/cm (±7 px), side heights 2.6075 px/cm
  (±0.5 px, y=0 at px 1085.2), top 2.588 px/cm along the box. Front: 3.42 px/cm on the cab panel plane,
  2.46 px/cm on the box front face (it sits ~1.4 m further back). Back: 3.49 px/cm.

## Sides (yaw 90 coordinates, x = -forward)

| Part | x | y | Note |
|---|---|---|---|
| **Box side** | **-115..+298** | **91..330** | The big surface: 413 × 239 cm, completely flat. A thin bottom rail at y≈91..100 also takes paint |
| Cab (front panel, door, rear pillar) | -270..-115 | 50..235 | Door ≈ x -235..-150. Door handle ≈ x -175, y 130; indicator lamp ≈ x -160, y 118 (unpaintable) |
| Cab window | ≈ -225..-140 | 150..230 | Glass |
| Wheel arch / fender | -240..-150 | 40..100 | Takes paint, curved |
| Chassis, tanks, wheels | | < 91 behind the cab | **Unpaintable** |

- **Side layers that start ahead of x≈-100 paint the box front face** (c5 band from x -110: the whole band
  showed up on the box front above the cab). Keep box-side art at x ≥ -100, or accept a coloured front face.
- The cab sides take paint from y≈50 up to the roof (y≈235). Good cab band: y≈90..145 (under the window).

## Top (pitch 270)

| Part | y (top) | x | Note |
|---|---|---|---|
| Box roof | ≈ -115..+298 | ±112 | Flat. Same numbers as the side x |
| Cab roof | ≈ -230..-130 | ±100 | Lower and narrower; reads ~50 cm too short in the top grid (perspective) |

- With roll 0: width = x (across), length = y (along the truck). Top layers wrap down the front faces.

## Recommended layer order

sides → top → back → front (front last and narrow, it leaks onto the box front face and the cab corners).
