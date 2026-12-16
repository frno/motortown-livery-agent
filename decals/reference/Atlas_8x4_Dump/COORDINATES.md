# Atlas_8x4_Dump – coordinates and projections

Measured in the 41shots livery editor (vehicleKey `Atlas_8x4_Dump`). Units ≈ cm. Use these as a starting point and verify with a render.

## Layer fields

`decalKey`, `color{r,g,b,a}`, `position{x,y}`, `rotation{pitch,yaw,roll}`, `decalScale`, `stretch`, `coverage` 1, `flags` 12 (14 = mirror to the opposite side). Later layers are drawn on top. Max 30 layers.

## Projections

| Surface | pitch | yaw | Position |
|---|---|---|---|
| Left side | 0 | 90 | x = -forward (viewer-right = backward), y = height |
| Right side | 0 | 270 | x = +forward |
| Front | 0 | 180 | x = viewer-right, y = height |
| Back | 0 | 0 | x = viewer-right, y = height |
| Top | 270 | 0 | negative y = forward, positive y = backward, +x = the truck's left |

Cluster rule (text that should read the same on both sides): the left side uses `CL+du`, the right side `-CL+du`.

## Sides (≈1.7 px/cm in a 1750 px screenshot)

- Ground y=0, cargo bed top y≈294, cab roof y≈315.
- Cab: front x≈-443, rear x≈-211. Cargo bed: x≈-211..436.
- Cab window y≈209-279 (glass does not take decals). Cab bottom edge y≈129.
- Side panel on the cargo bed: y≈203-294. Fenders/wheels below y≈129.
- Built-in "scm" mark: x≈-146..-82, y≈190.
- Door center ≈ x -375..-270 (left), y≈172.

## Front (≈3.15 px/cm, center px 875)

- Bumper y≈45-80 (width ±122), grille y≈107-167 (±103), headlights y≈85-103, front panel y≈180-200.
- Windshield y≈212-282 (no decals). Fog lights x≈±(86..110) cannot be painted. License plate recess x≈±17.

## Back (≈3.0 px/cm)

- Tailgate y≈130-297, width ±125. Unpaintable dark areas x≈±(77..102), y≈175-230. Ribs x≈±(35..52).
- The lower 45° bevel (y≈130-180) receives side bands (full-width magenta looks good).

## Top / cargo bed

- Floor y≈-155..+430, x ±80; sloped walls out to ±145. Tailgate top surface y≈404-436.
- Top decals also hit the tailgate, so end floor lines before y≈400.
- Longitudinal bands in the top view: roll 90, length = 230·scale·stretch.
- Floor text: x=0, y positive (e.g. 190), roll 0. If you swap x/y it becomes a misplaced ring.

## Sizes

- Rectangle: ≈230 × 115 per scale. Thickness T: `scale = T/115`. Length L: `stretch = L/(230·scale)`.
- Word text (`Recycling_Recycle_*`): width ≈ 230·scale.
- `Arrows_Chevron_01`: points down at roll 0; in the left view, roll 270 points forward.

## Projection and leakage (measured with `calib/calib1-4.py`, Dec. 2026)

Each projection paints **all** surfaces it hits within its x/y range. The last layer wins.

- **Side projection (yaw 90/270)** is also stretched over the front, tailgate, roof, cab roof and
  cargo bed floor. The floor is at y≈130-145. A side band covering this height colors the entire floor,
  and a band extending to x≥440 colors the edges of the tailgate (the outermost ~15 cm).
  Cab side from y=20 to 330 colors the entire front and the cab roof.
- **Back projection (yaw 0)** wider than ±100 paints the side walls of the cargo bed all the way to
  the middle of the vehicle. Keep tailgate decals within ±100, or place the side layers after them.
- **Front projection (yaw 180)** wider than ±118 paints the cab sides. Keep within ±118.
- **Top (pitch 270)** hits the floor and the sloped walls (±145) and leaks slightly down onto
  the side edges. Floor decals must come **after** the side layers, otherwise they get painted over.
- Recommended order for full-coverage designs: sides -> top/floor -> back (±100) -> front (±118).

## Screenshot scale (41shots, 1750×1308 scene)

| View | px per cm | Origin (px) | Note |
|---|---|---|---|
| Left | 1.684 | x=0 at 894, y=0 at 957 | +x = toward the right in the image |
| Right | 1.684 | x=0 at 894, y=0 at 957 | mirrored x |
| Front | 3.15 | x=0 at 875, y=0 at 1220 | |
| Back | 2.92 | x=0 at 875, y=0 at 1175 | |
| Top | 1.3525 | position y=0 at px-x 858.6, position x=0 at px-y 657 | front on the left, +position-y = toward the left in the image |

Tools for agents that cannot see images: `decals/tools/gridview.py` (shows the image as a
color grid in cm), `measure.py`, `blobs.py`, `ascii_view.py`, `thumbs_ascii.py`.
Run a render in the background with `decals/tools/render.ps1` (writes `<prefix>.done` when finished).

## Pitfalls

- Side decals are projected through the vehicle and can cause stripes on the inside of the cargo bed and the rear corners.
- The preview body color must match the planned base paint.
- Render: `cd decals/tools && node shot.mjs <json> <prefix> '#hex'` (3-5 min, run one at a time).

Example: `../../atlas_8x4_dump_cyberpunk/generate.py`. Reference skins: `skin1-5.txt` in this folder.
