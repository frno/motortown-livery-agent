# Lamas: coordinates (small van; measured with `calib/calib1-4.py`, Dec. 2026)

Units are about cm. Always verify with a render. Same layer fields as the other vehicles (`flags` 12, 14 = mirror).
Rectangle is about 230 x 115 per scale unit (long flat bands about 240 per scale x stretch, *unverified*).
Calibration renders: `calib/c1..c4*_*.png`. Fits are in `decals/tools/gridview.py` (`CALS["Lamas"]`).

## Projections

| Surface | pitch | yaw | Position | Status |
|---|---|---|---|---|
| Left side | 0 | 90 | x = -forward, y = height | OK |
| Right side | 0 | 270 | x = +forward, y = height | OK. Text still reads left to right with the same layout |
| Front | 0 | 180 | x = viewer-right, y = height | OK, leaks onto the hood corners and A-pillars (see below) |
| Back | 0 | 0 | x = viewer-right, y = height | Paints the tailgate band and streaks along the sides (see below) |
| Top | 270 | 0 | negative y = forward, +x = vehicle's left | OK |

- **Origin x=0** is in the middle of the body (c3s: orange line x=0 lands on the sliding door, 873 px). Nose x ≈ -168,
  rear x ≈ +174 (yaw 90). Ground y = 0, roof y ≈ 184.
- Scale in the side views: 4.385 px/cm horizontally, 4.36 px/cm vertically (images are 1750 x 1310).

## Left side (yaw 90 coordinates, x = -forward)

| Part | x | y | Note |
|---|---|---|---|
| Nose / bumper | -168..-140 | 20..95 | Curved, bands bend |
| Cab door | -139..-36 | 40..160 | Window (glass, unpaintable) y 122..160, handle x -59..-45 y 104..109 |
| Sliding door | -27..69 | 40..184 | Sliding rail and handle x -12..-8 y 93..109 |
| Rear side panel | 70..164 | 40..184 | Dark moulding strip y 82..88 over x 70..164 (unpaintable) |
| Tail lamps | 165..175 | 60..100 | Built in |
| Front wheel arch | -108..-53 | < 63 | Wheel is dark and unpaintable |
| Rear wheel arch | 82..133 | < 63 | Same |
| Roof | all | 184 | Side layers whose box reaches y 184 paint the roof across their half |

Best full-length band height: **y ≈ 64..100** (clear of the arches at 63 and the window at 122).
Cab window: y 122..160 over x -139..-36. The roof pillar curve in front of the door is paintable above it.

## Front (yaw 180), 5.4 px/cm at the bumper plane

- c3fbh: the horizontal line y=125 lands on the grille panel, y=75 on the bumper top (only valid up to y ≈ 130).
- Paintable: bumper, headlight surround, grille panel with the badge, hood top edge, roof front edge.
  Headlights and fog lamps (amber) are unpaintable; the windshield is glass.
- **Leakage** (c4f, a ±200 field at y 0..400): the front paints the hood corners/A-pillar (cyan blobs on the left view),
  roof front edge x -168..-100, nose x -168..-150. It does NOT reach the doors. Keep front layers narrow.

## Back (yaw 0)

- c4b: a ±200 field paints the whole tailgate, bumper and roof back edge, **and streaks along both sides from the rear
  to x = 0** (the left view is magenta from x = 0 to the rear). A rear band therefore continues as a side stripe.
  Put the back layers FIRST if the sides must stay clean, or keep them in the stripe height so it looks intended.
- Tail lamps and the number-plate recess are unpaintable.

## Top (pitch 270)

- Roof covers x ±55 (the top views are perspective: roof 4.17 px/cm sideways, ~4.05 px/cm lengthways).
- c4t: a top band of x ±30 paints the roof and the hood. The roof edge row y = -450 style cross bands wrap down the
  windshield. Top is not used in the Postman Pat livery.

## Recommended layer order

back (if used) -> stripes -> text (covers are long!) -> badges -> front.
