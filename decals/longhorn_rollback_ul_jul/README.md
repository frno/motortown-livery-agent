# Christmas – Longhorn_Rollback_UL

Christmas theme for the Longhorn rollback (`Longhorn_Rollback_UL`), 30/30 layers.

![3D](preview/jul_page.png)

## Base paint

**Deep Christmas red**: `#8C0A14`, RGB **140, 10, 20**. Matte or glossy both work.

The design is made for this color: gold, green and white should stand out clearly against red.

## Contents

| Area | Motif | Layers |
|---|---|---|
| Cargo bed (seen from above) | Christmas tree being "transported" with the tip toward the cab: three green triangles, brown trunk, gold star and five baubles (gold, red, white) | 10 |
| Cab, both sides | Snow-covered lower part (snow below the door handle and above the fender), two snowdrifts, a white snowflake and a gold star | 2 × 7 |
| Roof / hood / front | "Gift": gold ribbon from the roof over the hood and down the grille to the bumper, with a bow on the roof (two loops, a knot and two short tails) | 6 |

> In 41shots, one of the tail layers may appear turquoise. That is only the editor's highlight of the selected layer and does not show in the game.

## Usage

1. Paint the truck `#8C0A14` in the game's paint menu.
2. Paste the contents of [`longhorn_rollback_ul_jul.json`](longhorn_rollback_ul_jul.json) into the decal editor.

## Changing the design

Edit `generate.py`, then run:

```bash
python3 generate.py
node ../tools/shot.mjs longhorn_rollback_ul_jul.json preview/jul '#8c0a14'
```

See [`../README.md`](../README.md) for setup.

## Coordinates for Longhorn_Rollback_UL

Measured in 41shots. `fwd` is the distance forward from the vehicle's origin.

- **Sides** (pitch 0): yaw 90 = left side, `x = -fwd`. Yaw 270 = right side, `x = +fwd`. `y` is height.
  - Front bumper ≈ fwd 420. The door panel is about fwd 40–260 and y 100–190, with the window above y ≈ 190.
  - The right side has an exhaust pipe behind the door, so the motif there must sit about 30–60 units further forward.
- **Top** (pitch 270, yaw 0): `y` negative = forward, `x` positive = right side.
  - The bed is about y −85 (front) to 720 (rear) and x ±115.
- **Front** (pitch 0, yaw 180): the hood is at about y 195–200.
- **Scale:** `decalScale 1` ≈ 230 units.
- `GeomShape_01_012-triangle` with roll 0 seen from above points **backward**. Use roll 180 to point forward.
- From above, `stretch` narrows the width across. Therefore use a long band along the truck with roll 0 and low stretch, for example scale 2.4 and stretch 0.09.
- The roof has a glass sunroof, and glass does not take decals.
