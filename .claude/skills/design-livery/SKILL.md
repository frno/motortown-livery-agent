---
name: design-livery
description: Design a themed MotorTown livery (decal JSON) for a given vehicleKey, test it in the 41shots livery editor headlessly, and save it under decals/. Use when the user asks for a new decal/livery/theme for a vehicle.
---

# Design a MotorTown livery

The user gives a vehicle (for example `{"vehicleKey":"Longhorn_Rollback_UL","decal":{"decalLayers":[]}}`) and a theme. Produce a tested design, then tell the user which **base paint** to use in-game.

**Step 0:** run `cd decals/tools && node preflight.mjs`. It must print `READY` (Playwright + Chromium, python with numpy/Pillow, access to 41shots). Apply the fixes it prints. If it still fails but you have Playwright MCP (`browser_run_code_unsafe`), render with `tools/mcp_shot.mjs` (see "Rendering via Playwright MCP" in `/AGENTS.md`). Otherwise stop and tell the user instead of designing without renders.

**Then** check the vehicle in the **Vehicle registry** in `/AGENTS.md`. If the vehicle is missing or `partial`, calibrate it (see "Calibrating a new vehicle") before you design, or tell the user that the placement is unverified.

**This skill is a living document.** When you learn something (a coordinate, a leak, a scale formula, a decal quirk), add it here in the right section, or fix the wrong text, in the same change. Also update the registry row in `/AGENTS.md`. Follow "Keeping knowledge current" in `/AGENTS.md`.

## Output layout (required)

```
decals/<vehiclekey_lowercase>_<theme>/
  generate.py          # source of truth; writes the JSON
  <same-name>.json     # {"vehicleKey": ..., "decal": {"decalLayers": [...]}}
  preview/             # screenshots from tools/shot.mjs
  README.md            # base paint (hex + RGB), contents table, usage, measured coordinates
```

Base new designs on `decals/longhorn_rollback_ul_jul/generate.py`, which has the `add`/`top`/`side` helpers. The setup is documented in `decals/README.md`.

## Hard rules

- **Max 30 layers.** Assert this in `generate.py`.
- Layers later in the list draw **on top**.
- Use `flags: 12` and `coverage: 1` unless you have a reason not to.
- Write user-facing text (READMEs, replies) in **English**.

## Preview / test loop

```bash
cd decals/tools && npm install --no-bin-links    # once; the Windows mount has no symlinks
cd ../<design> && python generate.py
node ../tools/shot.mjs <name>.json preview/<prefix> '#RRGGBB'   # body colour = planned base paint
```

- `shot.mjs` imports the design into https://41shots.cc/livery/, sets the preview body colour, turns guides off, and saves `_page.png` (3D) plus `_Left/_Right/_Front/_Back/_Top.png`.
- A run takes about 1–4 minutes. Use a long `initial_wait` (around 300 s).
- **Never run two renders at the same time.** Concurrent WebGL instances crash the browser.
- A cyan-highlighted shape in the shots is the editor's selected layer, not a bug in the design.
- Always pass the body colour. On the default yellow, gold decals disappear.
- To inspect details, crop the images (for example with `sharp`). The full-size orthographic shots are small.

## Calibrating a new vehicle

Before designing, place large number decals (`Numbers_01_*`, scale 0.3, contrasting colours) on a grid and render them:

- sides: yaw 90 and yaw 270, x in −400..400, y in 0..300
- top: pitch 270, yaw 0, y in −400..700, x ±100

Read the screenshots and write the measured ranges into the design README.

A proven 4-step recipe is in `decals/reference/Golima_Semi/calib/calib1-4.py`. Copy it and change `VEHICLE`:
1. Paint every surface in its own colour and draw a grid.
2. Add markers to check orientation.
3. Draw colour-coded stripes for scale and origin. Measure them with `tools/fitstripes.py <png> cols|rows red=-600 green=-500 ...`.
4. Paint each projection alone to see where it leaks.

Queue several renders with `tools/render_queue.ps1 <dir> '#151515' a.json:pa b.json:pb` (it runs them one at a time and writes `queue.done`). Then add the vehicle to `CALS` in `tools/gridview.py`, write `decals/reference/<Vehicle>/COORDINATES.md`, add a `## <Vehicle>` section below, and add or update its row in the Vehicle registry in `/AGENTS.md`.

## Coordinate conventions (same on all four measured vehicles; verify per vehicle)

- **Position x** is the viewer's right when looking along the projection:
  - yaw 90 (left side): `x = -fwd`
  - yaw 270 (right side): `x = +fwd`
  - y is height.
- **Top** (pitch 270, yaw 0): y negative = forward, x positive = vehicle's **left** side (confirmed on Longhorn calib5, Dec. 2026: a top marker at x=+60 lands on the half the left side paints; the early "right side" note was wrong).
- **Front:** yaw 180.
- **Scale:** `decalScale 1` ≈ 230 units. Numbers at 0.12 are too small to see in screenshots.
- `roll` rotates the decal. `stretch` changes the aspect ratio. For a snowflake, use 3 thin rectangles (`stretch 0.09`) at roll 0/60/120.
- Side projections can bleed onto racks, mirrors and exhausts. Check both sides separately, because they are often asymmetric.
- **Rectangles:** the native rectangle is about 230 × 115 per scale unit, and `stretch` narrows the *native x axis* (before roll).
  - For a long band along the vehicle seen from the top, use roll 0 with a big scale and low stretch, for example scale 2.4 and stretch 0.09.
  - roll 90 with low stretch gives a wide band *across* the vehicle instead.
- **Triangles:** `012-triangle` at roll 0 seen from the top points toward the **rear**. Use roll 180 to point it forward.
- A top-projected band also continues down the front face (hood → grille → bumper). This is great for "ribbon on a present" looks.
- Large side shapes (scale above 1) whitewash fenders and the bed front. Keep the height with stretch around 0.5 and check against the door handle.
- Glass parts (windows, roof hatch) do not take decals.
- Design advice: one clear idea per surface reads better than small icons. Small leaf/berry clusters read as blobs at game distance.

## Atlas_8x4_Dump (measured; see `decals/atlas_8x4_dump_cyberpunk/`)

Full table: `decals/reference/Atlas_8x4_Dump/COORDINATES.md`. Write a `COORDINATES.md` like it for each new vehicle.

- Side views are about 1.7 px/cm. Ground y=0, bed top y≈294, cab roof y≈315, cab window y≈209-279 (no decals).
- Extents: cab front x≈-443, cab rear x≈-211, bed rear x≈436 (left side yaw 90: x = -fwd).
- Bed side panel upper band is y≈203-294. Fenders sit below y≈129. The "scm" badge is at x≈-146..-82, y≈190.
- Front (yaw 180): bumper y≈45-80 (±122), grille y≈107-167 (±103), cab front panel y≈180-200. Fog lamps at x≈±(86..110) are unpaintable.
- Back (yaw 0): tailgate y≈130-297 (±125); unpaintable rects at x≈±(77..102), y≈175-230.
- Top (pitch 270): bed floor y≈-155..+430, x ±80. Keep floor lines ending before y≈400 (the tailgate catches them). Floor text needs `x=0, y>0` with roll 0 (x/y swap gives a wrong ring).

## Golima_Semi (measured; see `decals/reference/Golima_Semi/COORDINATES.md`)

Long-nose 6x4 tractor with a sleeper. Use `gridview.py ... --vehicle Golima_Semi`.

- **Origin x=0 is on the chassis ~1.5 m behind the sleeper**, so almost everything paintable is at negative x (yaw 90).
- Sides (yaw 90): hood x≈-600..-470 (y 130..224), cab/door x≈-420..-310 (y 120..295, window y≈228-272), sleeper x≈-300..-150 (y 120..320). Air cleaner x≈-470..-420 and exhaust stack x≈-320..-300 are unpaintable.
- Good full-length band height: y≈130-220 (shared by hood, door and sleeper).
- **Back (yaw 0) paints nothing.** The sleeper rear wall is painted by the side projections (each side covers its half).
- **Front (yaw 180) leaks ~340 cm back** (hood sides, cab sides, cab roof, sleeper front). Grille and bumper are unpaintable. Put front layers after the sides and keep them narrow (±135, y<145, for the fender fronts only).
- Top (pitch 270): hood y≈-600..-450, cab roof y≈-420..-310, sleeper roof y≈-300..-160. With roll 0, width = x and length = y.
- Order: sides → top → narrow front.

## Trailer_Tanko40 (measured; see `decals/reference/Trailer_Tanko40/COORDINATES.md`)

Three-axle cylindrical tank trailer. Use `gridview.py ... --vehicle Trailer_Tanko40`.

- Origin x=0 is mid-tank. Tank sides (yaw 90): x≈-600..+650, y≈145..395. Flat middle zone: x -560..+600, y 160..380. Best full-length band: y≈200–340.
- The "scm" cabinet sits at x≈-540..-410, y 145..250 on both sides. A pipe at the bottom rear (x>+100) hides y<165.
- End caps (yaw 180/0) are circles, radius ≈123 cm, centred at y≈270. The rear ladder at x≈+47..+90 is unpaintable.
- **End-cap layers wider than ±90 leak onto half of a tank side (to x=0).** Keep them within ±90, or draw the side layers after them.
- Top (pitch 270): top y uses the same numbers as side x. Dark walkway grates at x ±(55..95) are unpaintable; the paintable centre strip is x ±50. Manholes are at y≈-315, +40, +390. Top bands wider than ±60 wrap down the sides.
- Order: end caps (±90) → sides → narrow top.

## Longhorn_Rollback_UL (measured; see `decals/reference/Longhorn_Rollback_UL/COORDINATES.md`)

6x4 day-cab rollback tow truck with a long flatbed. Use `gridview.py ... --vehicle Longhorn_Rollback_UL`.

- Origin x=0 is at the front of the flatbed (behind the headache rack). Cab at negative x (yaw 90): bumper x≈-405, cab rear x≈-90. Deck x≈-40..+760.
- Sides (yaw 90): hood side x -395..-250 (y 110..195), door x -260..-100 (y 105..195, window y≈195-262), cab rear corner x -140..-90 (up to y≈285). Good cab band: y≈110-190. The deck side is only a 15 cm strip (y 117..132), so that is the only full-length band.
- **Right-side exhaust stack** at forward ≈ +95..+120 is unpaintable. The door handle (x≈-175, y≈140) too.
- **Side layers paint the deck floor / roof / hood top** across their half whenever their height range covers those surfaces (deck floor y≈117..135). Put top layers after the side layers if the deck must look clean.
- Front (yaw 180): grille ±62 and headlights unpaintable; paint the hood nose (±85, y 160..195) and fender fronts. A wide front field leaks back to x≈-250 on the sides → draw front layers before the sides, or keep them within ±60.
- Back (yaw 0) is useless (only streaks along the deck). Top (pitch 270): deck floor y -50..+760, x ±112 (the big canvas). Cab roof/hood read ~50/25 cm too far forward in the top grid (perspective).
- Order: front → sides → top.

## Lamas (measured; see `decals/reference/Lamas/COORDINATES.md`)

Small panel van (cab, sliding door, tailgate). Use `gridview.py ... --vehicle Lamas`.

- Origin x=0 is mid-body (on the sliding door). Left side (yaw 90): nose x≈-168, cab door -139..-36 (window y 122..160), sliding door -27..69, rear side panel 70..164, rear x≈+174. Roof y≈184. Side scale 4.385 px/cm.
- Wheel arches y<63 (x -108..-53 and 82..133). A dark moulding strip at y 82..88 over x 70..164 does not take paint. Full-length band height: y≈64..100.
- Back (yaw 0) paints the tailgate **and streaks along both sides from the rear to x=0**. Front (yaw 180) only leaks onto the hood corners/A-pillars, not the doors.
- Postman Pat design: `decals/lamas_postman_pat/` (red `#D6202A`).

## Atlas_6x2_Flatbed (measured; see `decals/reference/Atlas_6x2_Flatbed/COORDINATES.md`)

6x2 flat-front cab with a long drop-side flatbed. Use `gridview.py ... --vehicle Atlas_6x2_Flatbed`. Designs: `decals/atlas_6x2_flatbed_offroad_service/` (yellow `#E6B422`), `decals/atlas_6x2_flatbed_rural_delivery/` (green `#1F5A32`).

- Origin x=0 is on the bed, ~190 cm behind the cab. Left side (yaw 90, x = -forward): cab/bumper x -437..-190, bed side x -190..+505. **The bed side is the big flat surface: y 119..209 (695 x 90 cm).** Cab roof y≈311, cab window y 213..282 (glass).
- **Right-side exhaust stack** at forward +205..+230 is unpaintable. Put right-side text at forward ≥ 235.
- Front (yaw 180) paints the whole front face (roof edge, hood panel, grille bars, bumper) and does not reach the doors. **Back (yaw 0) paints the tailgate and streaks along both bed sides from the rear to x≈-190** (not the cab). Use only a tailgate band in the same colour as the side skirt.
- Top (pitch 270): cab roof y -413..-243 (x ±105), bed floor y -180..+495 (x ±111). A top band over the roof wraps down the cab front face. Side layers also paint the bed floor and the roof, so draw top layers after the sides.
- Order: front → back → sides → top → roof details.

## Kira_Box (measured; see `decals/reference/Kira_Box/COORDINATES.md`)

2-axle cab-over box truck. Use `gridview.py ... --vehicle Kira_Box`. Other Kira keys (unmeasured): `Kira_Flatbed`, `Kira_Tanker`, `Kira_Van`, `Kira_RollbackTow`. Design: `decals/kira_box_oda/` (orange `#F39A2B`).

- Origin x=0 is on the box, ~115 cm behind its front wall. Left side (yaw 90, x = -forward): cab x -268..-115 (window y 150..230 glass), **box side x -115..+298, y 91..330 (413 x 239 cm, flat)**. Side scale 2.59 px/cm.
- **Side layers starting ahead of x≈-100 also paint the box front face above the cab**; side layers past x≈+295 wrap onto the rear doors. Keep box-side art within x -100..+290.
- Back (yaw 0) paints the rear doors (x ±110, y 95..327) and does **not** leak onto the sides. The door split (x≈0) and locking bars (x≈±(5..20)) are drawn over decals. A big centred logo still reads well across both doors (v4 "oda" at x-height 50, x -90..+90, y 180..255, between the hinge brackets at y≈132/288; the user wanted it big like the real truck). Small art fits on one door.
- Front (yaw 180) paints the cab front panel, A-pillars, roof visor and the box front face above the cab; it wraps slightly onto the cab corners.
- Top (pitch 270): box roof y -115..+298 (x ±112), cab roof ≈ y -230..-130. Top layers wrap down the front faces.
- Order: sides → top → back → front.


## Technique lessons

- **Cutting letters out of word decals (lamas_postman_pat, Dec. 2026):** draw the word, then cover the unwanted letters with `GeomShape_01_002-rectangle` in the exact BASE PAINT colour. Pick words that start with (or contain) the letter: P = SEOGUIPO (`Recycle_29`), S = SERVICE (`_40`), T = TRANSPORT (`_39`), O = squeezed `GeomShape_01_007-ring`. Place glyphs from the thumbnail pixel columns in `decal_catalog/thumbs`: a 128 px column is `230*1.09*scale/128` cm wide and cap height is `0.97*230*scale*rows/128` (measured in renders; plain 230*scale put S/T 5-10 cm off). The cover colour must equal the base paint, so the design only works on that base. Draw covers before badges.

- **Side projections paint everything inside their box, also horizontal surfaces** (deck floors, roofs, hood tops), from the edge to the centre line. Measured on Longhorn (calib1/calib5, Dec. 2026) and seen on Atlas (bed interior stripes). Draw top layers after side layers when the top must stay clean.

- **Band length:** `stretch = L / (230 * scale)`. Scale gives thickness: `scale = T / 115`. Stretch is not the total length.
- **Flags 14** mirror to the opposite side geometrically: front stays front, so arrows and symmetric shapes work. Cluster rule: left side uses `CL+du`, right side `-CL+du`.
- **Chevron_01:** points down at roll 0. In the left view roll 270 points forward.
- **Slashes:** `RECT` with roll 70, scale .12, stretch 5 gives clean "/" speed bars.
- **Glitch text:** the same word twice, a magenta copy offset about 3 px under a cyan one.
- **Word decals are full width** (≈230×scale). Thin-font words (such as eXport) look dim; use a bright colour like yellow.
- **Rendering:** `cd decals/tools && node shot.mjs <json> <outPrefix> '#bodycolor'` takes 3-5 minutes. Run it in the background and wait. Never run two at once. The preview body colour must equal the planned base paint.
- **Side bleed:** side decals project through the truck and leave small stripes on interior walls. Accept them as minor.
- Always `assert len(layers) <= 30` in `generate.py`.
- **Word decal sizes (atlas_6x2_flatbed_offroad_service, Dec. 2026):** on the Atlas flatbed bed side (90 cm tall), `Recycling_Recycle_40` SERVICE at scale 0.75 spans ~250 cm, `_37` RECOVERY at 0.85 spans ~280 cm. A door panel only ~85 cm wide needs scale ≤ 0.28 (0.34 ran into the cab edge). Write text separately for both sides (right = -X, no flags 14).
- **Two words side by side (atlas_6x2_flatbed_rural_delivery, Dec. 2026):** bold word decals (`_23` DISTRICT, `_42` EXPRESS) render ~1.04 × 230 × scale wide, more than the thumbnail bbox (0.91) suggests. At scale 0.8 with centres 185 cm apart the words touched. Scale 0.72 with centres ±95 leaves an ~18 cm gap and fits the front part of the Atlas bed (forward -181..+181, clear of the right exhaust). Cap height ≈ 0.17 × 230 × scale.
- **Lower-case wordmarks from shapes (kira_box_oda, Dec. 2026):** geometric sans letters: o = `GeomShape_01_007-ring` (outer diameter 0.969·230·scale, stroke 0.185 of the diameter), d/a = ring + a `RECT` stem of the same stroke on the ring's right edge (d stem 1.5× the x-height, a stem 1×). 2 layers per d/a, 1 per o. Rendered shapes come out ~1.10-1.12× their nominal size (measured on Kira_Box: a 20 cm square rendered 22 x 24 cm), so allow ~10 % extra spacing. See `oda()` in `decals/kira_box_oda/generate_v2.py`.
- **Fruit from shapes (kira_box_oda v3, Dec. 2026; helpers `apple`/`cherries`/`strawberry`/`bar`/`oval` in `decals/kira_box_oda/generate_v3.py`):** apple = 2 overlapping circles offset ±0.32 r (gives the dip) + bar stem + ellipse leaf + light ellipse highlight + offset darker circle as shadow (6 layers). Cherries = 2 circles + 2 thin rotated `RECT` bars from one joint + ellipse leaf (5). Strawberry = `025-heart` at roll 0 (point down) + `009-star` calyx (2). At stretch 1 the heart reads as a heart; stretch 0.78 helps a little. Seeds would make it clearer if layers allow. Halved figs (concentric circles) read as targets even with a neck, and the user preferred simple whole fruit.
- **Mini landscape scenes from shapes (rural_delivery):** `012-triangle` = mountains/pine trees (height = 0.83·230·s, width = 0.96·230·s·stretch), a smaller cream triangle on top = snow cap, square + red triangle = house, circle = sun. Use flags 14 so the scene is mirrored to the same end of the vehicle on the other side. 11 layers give a readable scene in a 250 × 60 cm area.

## Useful decal keys

The full list comes from the palette in 41shots (`#palette [title]`). **A full scrape is stored in `decals/reference/decal_catalog/`** (`README.md`, `catalog.json`, contact sheets in `sheets/`). Read it before designing.

- **The game has no letter decals, only whole word decals** (`Recycling_Recycle_39` TRANSPORT, `_40` SERVICE, `_41` LOGISTICS, `_42` EXPRESS, `_23` DISTRICT, `_37` RECOVERY, and more). Company names are built from these, from the editor's Words tab, or from shapes.

- **Shapes:** `GeomShape_01_001-circle`, `002-rectangle`, `003-star` (6-pointed), `008-ellipse`, `009-star` (5-pointed), `011-square`, `012-triangle`, `021-star` (8-pointed burst), `023-ring`, `025-heart`
- **Halloween:** `Halloween_Bat01`, `Cat01`, `Ghost01`, `Pumpkin01`, `Skull01`, `Tree01` (a bare tree, which also works as a winter tree)
- **RPG** (full-colour icons; tint changes them): `RPG_01_038-cold` (snowflake), `147-deer`, `040-lightning`, and more
- **Others:** `Ornament_0X_0YY-ornament` (tribal swirls), `Flame_01_FlameNN`, `Numbers_01_*`, `Recycling_Recycle_*` (text)

## Finish

Report the base paint (hex + RGB) and summarise the motifs, with the layer count, to the user.

Before you report, update the knowledge files: new lessons go in this skill, coordinates go in `COORDINATES.md`, and the Vehicle registry and Design index go in `/AGENTS.md`. Tell the user which ones you updated.

- **Crop word decals to get single letters (acdc v2, Dec. 2026):** put a base-colour `GeomShape_01_011-square` over the unwanted part of a word decal. "A" = `Recycling_Recycle_25` (GU-JWA) minus "GU-JW"; "D" = `Recycling_Recycle_23` (DISTRICT) minus "ISTRICT"; "C" = `GeomShape_01_023-ring` at roll 90 (its opening is the C). That is 2-3 layers per letter and looks far cleaner than v1's letters built from rectangles/triangles (7+ layers per letter, rejected by the user). Prefer this.
- **Text on both sides:** `x` increases to the viewer's right on BOTH sides (yaw 90 and yaw 270), so use the same layout on both sides with a different centre x (Golima sleeper: right ≈ +232, left ≈ -226). Do not mirror x. Do not use flags 14 for text (it reads backwards), write separate left and right layers.
- **There is no lightning-bolt decal** (checked every contact sheet in `decal_catalog/sheets`, Dec. 2026). `RPG_01_040..045` are purple swirls, the Emergency/Arrows/Shapes sheets have none. A slanted bar + isosceles triangle looks nothing like a bolt (acdc v2, rejected).
- **Draw any polygon as right triangles (acdc v3):** `GeomShape_01_016-triangle` is a right triangle with the right angle at the bottom-left of its bbox (bbox 104 x 125 px of 128, so width = 0.8125*230*scale*stretch, height = 0.9766*230*scale). Split any triangle by the altitude onto its longest edge into 2 right triangles, then place each with roll = direction of the first leg (see `rtri`/`tri3` in `decals/golima_semi_acdc/generate_v3.py`). A 6-vertex bolt polygon = 4 fan triangles = 8 layers and renders sharp. Copy those helpers for any custom shape (bolts, arrows, stars, logos).
- `generate_*.py` + `render.ps1`: never reuse a preview prefix of an earlier design (a stale render overwrote committed images once). Use a new prefix per revision.
