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
python generate.py
node ../tools/shot.mjs longhorn_rollback_ul_jul.json preview/jul '#8c0a14'
```

See [`../README.md`](../README.md) for setup.

## Coordinates for Longhorn_Rollback_UL

The rough notes that used to be here were made before the vehicle was calibrated. The measured numbers are
now in [`../reference/Longhorn_Rollback_UL/COORDINATES.md`](../reference/Longhorn_Rollback_UL/COORDINATES.md)
(Dec. 2026). Check renders with `python ..\tools\gridview.py preview\jul_Left.png left --vehicle Longhorn_Rollback_UL --palette ...`.

Design notes that still apply:
- `GeomShape_01_012-triangle` with roll 0 seen from above points **backward**. Use roll 180 to point forward.
- The gold ribbon is a top band (roll 0, scale 2.4, stretch 0.09). It also runs down the hood nose.
- The bow tails are kept short to stay off the dark unpaintable panel at the rear of the cab roof (an
  earlier note called it a "glass sunroof"; see the Top section of COORDINATES.md).
