# MotorTown decal catalog (from the 41shots palette)

All decals available at https://41shots.cc/livery/ (the **Decals** tab), fetched with
`decals/tools/scrape-palette.mjs`. Use this *before* you design a livery.

```
catalog.json   # {category: [decalKey, ...]} + __wordStyles
thumbs/        # 128px PNG per decalKey (white drawing, transparent background)
sheets/        # contact sheets per category with key names (see these to pick decals visually)
```

Update again:

```bash
cd decals/tools
node scrape-palette.mjs                  # fetches catalog.json + full thumbs (large, 2048px)
npm i --no-save sharp && node catalog-sheets.mjs   # creates sheets/ and shrinks thumbs
```

Note: the Flame category shows 65 in the tab, but only 64 cells were read.

## Most important: the game has no letters, only whole words

The editor's **Words** tab cuts words from the words below and covers surplus letters with shapes.
Styles: `bold`, `italic`, `extrabold`, `display` (only BUS/TAXI), `light`.
All decals are white and are colored with `color`.

Word decals (`Recycling_Recycle_NN`, category **Text**):

| Key | Word | Style |
|---|---|---|
| `Recycling_Recycle_11` | RECYCLING | bold |
| `Recycling_Recycle_12` | WASTE | extrabold |
| `Recycling_Recycle_13` | MANAGEMENT | bold |
| `Recycling_Recycle_14` | MANAGEMENT | italic |
| `Recycling_Recycle_15` | WASTE | italic |
| `Recycling_Recycle_16` | ECO-FRIENDLY | italic |
| `Recycling_Recycle_17` | ECO | italic, large |
| `Recycling_Recycle_18` | eco | small, italic |
| `Recycling_Recycle_19` | MEDIO AMBIENTE | two lines |
| `Recycling_Recycle_20` | BUSLINE | italic |
| `Recycling_Recycle_21` | TAXILINE | italic |
| `Recycling_Recycle_37` | RECOVERY | light |
| `Recycling_Recycle_38` | OJI | extrabold, large |
| `Recycling_Recycle_39` | **TRANSPORT** | bold |
| `Recycling_Recycle_40` | **SERVICE** | bold |
| `Recycling_Recycle_41` | **LOGISTICS** | light |
| `Recycling_Recycle_42` | **EXPRESS** | bold |
| `Recycling_Recycle_43` | eXport | light |
| `Recycling_Recycle_44` | eXport | light, italic X |
| `Recycling_Recycle_23` | DISTRICT | bold |
| `Recycling_Recycle_24` | JEJU | extrabold |
| `Recycling_Recycle_25` | GU-JWA | bold |
| `Recycling_Recycle_26` | DASA | extrabold |
| `Recycling_Recycle_27` | GWANGJIN | bold |
| `Recycling_Recycle_28` | HALLIM | bold |
| `Recycling_Recycle_29` | SEOGUIPO | bold |
| `Recycling_Recycle_30` | GAPA | extrabold |
| `Recycling_Recycle_31` | ARA | extrabold |
| `Recycling_Recycle_32` | SANHO | bold |
| `Recycling_Recycle_33` | GANGJUNG | bold |
| `Recycling_Recycle_34` | AEWOL | bold |
| `Recycling_Recycle_35` | SEONGSAN | bold |
| `Recycling_Recycle_36` | OEDO | extrabold |
| `Ambulance_01_Ambulance_decal_1` | EMS | extrabold |
| `Ambulance_01_Ambulance_decal_2` | EMERGENCY | bold |
| `Ambulance_01_Ambulance_decal_3` | AMBULANCE | bold |
| `Transport_Bus` | BUS | display |
| `Transport_Taxi` | TAXI | display |

Words that suit a logistics company: **LOGISTICS, TRANSPORT, EXPRESS, SERVICE, DISTRICT, RECOVERY**.
For a company name that doesn't exist as a word: use the Words tab in the editor (it assembles letters
from the words above), or build letters from shapes (`002-rectangle`, `012-triangle`).

## Categories

| Category | Count | Contents |
|---|---|---|
| Numbers / Numbers+ | 101 / 111 | `Numbers_01_*` numbers 0–100 (bold geometric sans), plus `Recycling_0t`–`9t` (block/stencil numbers in a square) |
| Text | 38 | Word decals, see the table above |
| Shapes (GeomShape + GeomShape_02) | 33 | Basic shapes: circle, rectangle, 6-/5-/8-point star, cross, trapezoid, ring, ellipse, square, triangles, kite, trefoil, semicircle, rhombus, pentagon, hexagon, parallelogram, arrow, heart. `GeomShape_02_Shape01` (horseshoe-shaped "M"), `02`–`05` arcs and quarter circle, `06` checkerboard band, `07` thin band, `08` two offset squares |
| Arrows+ (Arrows + Pointer) | 43 | `Arrows_Arrow_01/02`, `Arrows_Chevron_01`, `Pointer_01_Pointer01`–`39` (pointed arrows, chevrons, arrows in circle/square) – good for a cyberpunk/technical look |
| Symbols / Recycling | 17 / 54 | Recycling icons, leaf, droplet (`Recycle_1`–`10`, `22`), plus ambulance symbols |
| Emergency / Ambulance | 14 | Cross, star (Star of Life), snake, ECG lines, EMS words |
| Flame | 64–65 | `Flame_01_Flame01`–`65` |
| Ornament 1–4 | 4 × 20 | `Ornament_0X_001`–`020`, tribal/decorative patterns |
| Halloween | 32 | Bat, cat, ghost, pumpkin, skull, trees … |
| RPG | 64 | `RPG_01_001-fire` … `150-bullet`, colored icons (tint changes them) |
| Animals | 3 | `Animals_01_Llama`, `Mammoth02` … |
| KoreanArt | 19 | Characters and plants (`KoreanArt_01_*`) |
| Transport | 2 | `Transport_Bus`, `Transport_Taxi` (words) |

See `sheets/<Category>.png` for a visual overview (`Numbers_.png` = Numbers+, `Arrows_.png` = Arrows+, `Shapes.png`).
