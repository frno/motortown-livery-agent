# AGENTS.md

Instructions for AI agents working in this repo. **Only agents work here.** Optimise for agents: keep
things short, factual and easy to grep. Updating the knowledge files (this file, `SKILL.md`,
`COORDINATES.md`) is part of every task (see "Keeping knowledge current").

## What this repo is

Liveries (decal designs) for the game **MotorTown**. Each design is a Python script that writes a decal
JSON. The user pastes that JSON into the in-game decal editor over a chosen base paint. Designs are
previewed headlessly in the web editor https://41shots.cc/livery/ through Playwright. Most of the work is
**measuring vehicle coordinates and checking renders without seeing them**. Text tools turn screenshots
into ASCII grids.

## Step 0: preflight (required before any design or calibration work)

Renders need **Playwright + Chromium** (`shot.mjs` drives the 41shots editor headlessly), plus Python with
numpy/Pillow for the analysis tools and internet access. Without them you design blind. Check first:

```powershell
cd C:\Development\motortown-livery-agent\decals\tools; node preflight.mjs   # exit 0 = READY
```

- Every failed check prints its fix. The usual fixes: `npm install --no-bin-links` (the playwright package;
  `node_modules` is not committed, so a fresh clone needs this), `npx playwright install chromium` (the
  browser, stored in `%LOCALAPPDATA%\ms-playwright`), and `python -m pip install numpy pillow`.
- Run the fixes yourself. If a check still fails (no network, install blocked) and you have no
  Playwright MCP either, **stop and tell the user**. Don't deliver a design that hasn't been rendered
  unless the user accepts that it is *unverified*.
- **Alternative: Playwright MCP** (for example Cline with the Playwright MCP server enabled). If preflight
  fails only on playwright/Chromium but your agent has `browser_run_code_unsafe`, render through MCP
  instead (see "Rendering via Playwright MCP"). Python/numpy is still required for the analysis tools.

### Rendering via Playwright MCP

Tested Dec. 2026 with `golima_semi_gulf`. It gives the same output as `shot.mjs` (same 5 views + page).
Images are 1750×1310 instead of 1308 (1 px vertical offset, `gridview.py` grids identical), so the
`CALS` calibrations still apply.

1. `node decals/tools/mcp_shot.mjs <design.json> "$env:LOCALAPPDATA\Cline\.playwright-mcp\<prefix>" '#RRGGBB'`
   writes `<prefix>.mcp.js` with the design JSON embedded and prints its path. Node only, no npm
   packages needed.
2. Call `browser_run_code_unsafe` with `filename` = that path. It runs synchronously (~1 min) and returns
   `Imported N decals - <Vehicle> ...`. **Do not run it while another render is running.**
3. Copy `<prefix>_*.png` into the design's `preview/` folder, then delete the `.mcp.js` file and the
   copied images from the MCP folder.

MCP limits (they are why the helper exists):
- The MCP server can only read and write files under its allowed roots (Cline:
  `%LOCALAPPDATA%\Cline` and `...\Cline\.playwright-mcp`). Files in the repo give "outside allowed
  roots", so both the code file and the screenshots must go there.
- The code sandbox has no `import`/`require`, so it can't read the JSON itself; the helper embeds it.
- If the MCP error lists different allowed roots, use one of those paths instead.

## Start here (read in this order)

1. `AGENTS.md`: this file. Repo map, rules, workflow and environment quirks.
2. `.claude/skills/design-livery/SKILL.md`: **the main domain knowledge**. Layer format, coordinate
   conventions, per-vehicle measurements, technique lessons and useful decal keys. Read it before any
   design work. Claude Code loads it as the `design-livery` skill; other agents should read the file.
3. The "Vehicle registry" below, then `decals/reference/<Vehicle>/COORDINATES.md` for the target vehicle.
4. `decals/reference/decal_catalog/README.md` + `catalog.json`: every valid `decalKey`. The game has
   **no letters, only whole words**.
5. The design folder closest to your task (see the index below). Copy its `generate.py` helpers.

## Repo map

```
AGENTS.md / CLAUDE.md          # agent instructions (CLAUDE.md only imports this file)
README.md                      # short human overview
decal.schema.json              # schema of the decal object (see "Known inconsistencies")
.claude/skills/design-livery/  # SKILL.md: the design procedure + all learned domain knowledge
agent-ref/                     # git-ignored local inspiration images (may be missing or empty)
decals/
  README.md                    # setup, workflow, analysis tool list
  tools/                       # render + analysis tools (see "Tools")
  reference/
    decal_catalog/             # catalog.json, thumbs/<decalKey>.png, sheets/<Category>.png
    Atlas_8x4_Dump/            # COORDINATES.md, skin*.txt (sample in-game skins), calib/
    Golima_Semi/               # COORDINATES.md, calib/ (calib1-5 .py/.json + renders)
    Trailer_Tanko40/           # COORDINATES.md, calib/
    Longhorn_Rollback_UL/      # COORDINATES.md, calib/
    Atlas_6x2_Flatbed/         # COORDINATES.md, calib/ (calib1,3,4,5)
    Kira_Box/                  # COORDINATES.md, calib/ (calib1,3,4,5)
  <vehiclekey_lowercase>_<theme>/   # one design per folder (see the index)
```

## Design index

| Folder | Vehicle | Theme | Base paint | Latest file (layers) |
|---|---|---|---|---|
| `longhorn_rollback_ul_jul` | Longhorn_Rollback_UL | Christmas | `#8C0A14` | `longhorn_rollback_ul_jul.json` (30) |
| `atlas_8x4_dump_cyberpunk` | Atlas_8x4_Dump | Cyberpunk "OEDO LOGISTICS" | `#0B0B12` | `atlas_8x4_dump_cyberpunk.json` (29) |
| `atlas_8x4_dump_neon_horizon` | Atlas_8x4_Dump | Synthwave | `#120A2A` | `atlas_8x4_dump_neon_horizon.json` (30) |
| `golima_semi_acdc` | Golima_Semi | AC/DC logo (AC + bolt + DC) | `#0A0A0C` | `golima_semi_acdc_v3.json` (28; v1 30, v2 20) |
| `golima_semi_freedom250` | Golima_Semi | Red/white/blue stripes | `#F5F6F2` | `golima_semi_freedom250_v2.json` (20) |
| `golima_semi_gulf` | Golima_Semi | Gulf racing | `#8EC3E6` | `golima_semi_gulf.json` (18) |
| `golima_semi_skrik` | Golima_Semi | "The Scream" (portrait) | `#2A4A8C` | `golima_semi_skrik_v2.json` (25) |
| `trailer_tanko40_freedom250` | Trailer_Tanko40 | Matches golima freedom250 v2 | `#F5F6F2` | `trailer_tanko40_freedom250_v3.json` (10) |
| `trailer_tanko40_gulf` | Trailer_Tanko40 | Matches golima gulf | `#8EC3E6` | `trailer_tanko40_gulf.json` (13) |
| `trailer_tanko40_skrik` | Trailer_Tanko40 | "The Scream" (landscape) | `#2A4A8C` | `trailer_tanko40_skrik_v2.json` (25) |
| `lamas_postman_pat` | Lamas | Postman Pat post van (red, gold stripe, "POST" cut from word decals, Jess the cat) | `#D6202A` | `lamas_postman_pat.json` (26) |
| `atlas_6x2_flatbed_offroad_service` | Atlas_6x2_Flatbed | Offroad service/recovery truck (yellow, charcoal skirt, chevrons, mud, SERVICE/RECOVERY) | `#E6B422` | `atlas_6x2_flatbed_offroad_service.json` (24) |
| `kira_box_oda` | Kira_Box | Oda grocery delivery (orange, white "oda" wordmark; v3: shape-built apple, cherries, strawberry) | `#F39A2B` | `kira_box_oda_v4.json` (30; v4 = v3 + big centred back logo; v2 figs + lavender parcel, v1 29) |
| `atlas_6x2_flatbed_rural_delivery` | Atlas_6x2_Flatbed | Green rural delivery truck "DISTRICT EXPRESS" (remote landscape with house, heart badge) | `#1F5A32` | `atlas_6x2_flatbed_rural_delivery.json` (25) |


- Tractor + trailer pairs (`golima_semi_X` / `trailer_tanko40_X`) share the palette and base paint.
  Change both together.
- `atlas_8x4_dump_cyberpunk/fredversion.txt` is a user-edited in-game export of that design. It is
  reference only and is not generated.

## Vehicle registry (mapped coordinates)

**This is the single list of vehicles whose coordinates are mapped.** Check it before any design. If the
target vehicle is missing or `partial`, calibrate it first (see "New vehicle checklist") or tell the user
that the placement is unverified. Keep this table updated (see "Keeping knowledge current").

Status: `full` = `COORDINATES.md` + `gridview.py` `CALS` entry + calibration scripts. `partial` = notes
only, so no `gridview.py` support. `—` = not available.

| vehicleKey | Type | Status | Coordinates doc | `CALS` | Calib scripts | Designs | Top gotchas |
|---|---|---|---|---|---|---|---|
| `Atlas_8x4_Dump` | 8x4 dump truck | full | `decals/reference/Atlas_8x4_Dump/COORDINATES.md` | yes | `reference/Atlas_8x4_Dump/calib/calib1-4.py` | cyberpunk, neon_horizon | Cab glass y≈209-279; fog lamps and tailgate rects unpaintable; floor lines must end before y≈400 |
| `Golima_Semi` | 6x4 long-nose tractor with sleeper | full | `decals/reference/Golima_Semi/COORDINATES.md` | yes | `reference/Golima_Semi/calib/calib1-4.py` (template for new vehicles) | freedom250, gulf, skrik, acdc | Origin is behind the sleeper (everything is at negative x); back (yaw 0) paints nothing; front leaks ~340 cm back |
| `Trailer_Tanko40` | 3-axle tank trailer | full | `decals/reference/Trailer_Tanko40/COORDINATES.md` | yes | `reference/Trailer_Tanko40/calib/calib1,3,4,5.py` | freedom250, gulf, skrik | End-cap layers wider than ±90 leak onto the sides; top paintable strip is only x ±50 |
| `Longhorn_Rollback_UL` | 6x4 day-cab rollback (flatbed) tow truck | full | `decals/reference/Longhorn_Rollback_UL/COORDINATES.md` | yes | `reference/Longhorn_Rollback_UL/calib/calib1,3,4,5.py` | jul | Origin at deck front (cab at negative x); right exhaust at forward +95..+120; deck side is a 15 cm strip; side layers paint the deck floor; back (yaw 0) useless |
| `Lamas` | Small panel van (cab + sliding door + tailgate) | full | `decals/reference/Lamas/COORDINATES.md` | yes | `reference/Lamas/calib/calib1-4.py` | postman_pat | Origin mid-body (nose x -168, rear +174); wheel arches below y 63; dark side moulding y 82..88 unpaintable; back (yaw 0) streaks along both sides to x 0; front only leaks onto hood corners |
| `Kira_Box` | 2-axle cab-over box truck | full | `decals/reference/Kira_Box/COORDINATES.md` | yes | `reference/Kira_Box/calib/calib1,3,4,5.py` | oda | Origin on the box (cab at negative x); box side x -115..+298, y 91..330; side layers ahead of x -100 paint the box front face, past +295 the rear doors; back (yaw 0) = rear doors only, no leak |
| `Atlas_6x2_Flatbed` | 6x2 flat-front cab + long drop-side flatbed | full | `decals/reference/Atlas_6x2_Flatbed/COORDINATES.md` | yes | `reference/Atlas_6x2_Flatbed/calib/calib1,3,4,5.py` | offroad_service, rural_delivery | Origin on the bed (cab at negative x, bed x -190..+505); bed side y 119..209; right exhaust stack at forward 205..230 unpaintable; back (yaw 0) paints the tailgate AND streaks along both bed sides; a top band wraps down the cab front |



Summaries of each vehicle are also in `SKILL.md` ("## <Vehicle>" sections). The registry says *what
exists and where*; the SKILL.md sections and COORDINATES.md hold the numbers.

## Hard rules

- **Max 30 layers** per design. `generate.py` must `assert len(layers) <= 30`.
- `generate.py` is the source of truth. **Never hand-edit the generated `.json`.** Edit the script and
  run it again.
- Output JSON shape: `{"vehicleKey": "<Key>", "decal": {"decalLayers": [...]}}`, written compactly
  (`separators=(",", ":")`) next to the script.
- Later layers draw on top. Defaults: `coverage: 1`, `flags: 12` (`14` = mirror to the opposite side).
- **Never run two renders at the same time.** Concurrent WebGL instances crash the browser.
- The preview body colour must equal the planned base paint. Exception: for coverage checks, use a dark
  colour such as `#2a2a2a`.
- **Revisions do not overwrite.** Keep v1 untouched and add `generate_vN.py` → `<name>_vN.json`, plus
  either `README_vN.md` or a "Revision N" section in the README, with a new preview prefix.
- All text (READMEs, comments, replies) is in **English**. A few older files still have Norwegian
  comments (`.gitignore`, one comment in `gridview.py`). Translate them when you touch them.
- Every `decalKey` must exist in `decals/reference/decal_catalog/catalog.json`.

## Design folder conventions

```
decals/<vehiclekey_lowercase>_<theme>/
  generate.py        # NAME/VEHICLE constants, palette tuples, add() + helpers, sections, assert, json.dump
  <name>.json        # generated
  preview/           # <prefix>_{page,Left,Right,Front,Back,Top}.png (+ optional <prefix>_crop_*.png)
  README.md          # title, Vehicle, Base paint (hex + RGB), Layers n/30, File, Preview prefix,
                     # palette table, contents table (layers → motif → where), usage, notes/lessons
```

Script patterns to reuse. Copy them; do not import across folders. Each script is standalone and stdlib-only.
- `add(key, x, y, pitch, yaw, roll, scale, stretch, color, flags)` builds one layer dict and rounds the values.
- `side(key, fwd, y, "L"|"R")` / `top(key, fwd_y, side_x)`: see `longhorn_rollback_ul_jul/generate.py`.
- `band(x0,x1,y0,y1,color)`, `oval(...)` and `bar(x0,y0,x1,y1,thick,...)` work in cm: see
  `trailer_tanko40_skrik/generate_v2.py` and `golima_semi_freedom250/generate_v2.py`. Long flat bands
  measure about 246 units per scale·stretch, not 230.
- Put a docstring at the top: what the design is, why the revision exists, and which coordinates it relies on.
- Comment the sections in layer order (`# ---- 1) SKY`, ...) and explain draw-order choices.

## Workflow

```powershell
# setup check (see "Step 0"); installs only if preflight reports a failure
cd C:\Development\motortown-livery-agent\decals\tools
node preflight.mjs

# generate + validate
cd ..\<design>
python generate.py
python ..\tools\validate.py <name>.json

# render in the background (1-5 min, longer than a tool-call timeout), then poll for the .done file
powershell -File ..\tools\render.ps1 . <name>.json preview\<prefix> '#RRGGBB'
#   -> wait until preview\<prefix>.done exists; the log is preview\<prefix>.log
# several renders, one after another:
powershell -File ..\tools\render_queue.ps1 . '#RRGGBB' a.json:preview\pa b.json:preview\pb   # -> queue.done
```

Check the result without viewing images, for example:
`python ..\tools\gridview.py preview\<prefix>_Left.png left --vehicle Golima_Semi --palette "r=#d22430,b=#141ecd"`.
If you can view images, also look at `_page.png` and crop the details. Delete stray `.done`/`.log` files
when you finish (they are git-ignored anyway).

## Tools (`decals/tools/`)

| Tool | Use |
|---|---|
| `preflight.mjs` | Checks Node, playwright, Chromium launch, python+numpy/Pillow and 41shots access. Prints fixes |
| `shot.mjs <json> <prefix> <#body>` | Imports into 41shots and saves the 3D page + 5 orthographic shots |
| `render.ps1`, `render_queue.ps1` | Run `shot.mjs` detached and write `.done` markers |
| `mcp_shot.mjs <json> <prefix> <#body>` | Writes a `.mcp.js` file for the Playwright MCP `browser_run_code_unsafe` (same flow as `shot.mjs`). Keep the two in sync |
| `validate.py [files]` | Checks design/calib JSON against `decal.schema.json`, the 30-layer limit and `catalog.json` keys. No args = all files |
| `gridview.py` | Screenshot → ASCII grid in decal cm coordinates. The vehicle must be in `CALS` |
| `ascii_view.py` | Screenshot → ASCII by palette, or `--stats` for the dominant colours |
| `fitstripes.py` | Fits px↔cm from coloured calibration stripes (gives the `CALS` numbers) |
| `measure.py`, `blobs.py` | Where a colour lands, in pixels |
| `paintmap.py` | Which cm areas of a view take paint |
| `coverage.py <calib_prefix> <design_prefix>` | Finds holes in full-coverage liveries |
| `thumbs_ascii.py "<glob>"` | Decal thumbnails as ASCII, or `--stats` |
| `scrape-palette.mjs`, `catalog-sheets.mjs` | Rebuild `reference/decal_catalog` (rarely needed) |

## New vehicle checklist

1. Copy `decals/reference/Golima_Semi/calib/calib1-4.py` to `decals/reference/<Vehicle>/calib/` and change
   `VEHICLE`. Render with a dark body (`#151515`) using `render_queue.ps1`.
2. Measure with `fitstripes.py` / `paintmap.py`. Add the vehicle to `CALS` in `gridview.py` (and to its
   `--vehicle` docstring).
3. Write `decals/reference/<Vehicle>/COORDINATES.md` with the same structure as Golima_Semi: projections table,
   origin, paintable ranges per surface, unpaintable parts, leaks and the recommended layer order.
4. Add a short `## <Vehicle> (measured; see ...)` summary to `SKILL.md`.
5. Add or update the row in the **Vehicle registry** (status `full`, every column filled in).
6. Commit the calibration scripts, JSON and renders under `decals/reference/<Vehicle>/calib/`.

## Environment quirks (Windows)

- **Use `python`, not `python3`.** `python` is 3.9 with numpy + Pillow. `python3` is 3.14 *without*
  numpy/Pillow, so the analysis tools fail with it. The `generate.py` scripts are stdlib-only and run with either.
  All docs use `python`. Write `python` in new docs too.
- Node 24 is available. `decals/tools` is an ES module package (`"type": "module"`).
- The shell is PowerShell, and `render.ps1` uses `cmd.exe /c` internally. Put `'#RRGGBB'` in single quotes.
- `shot.mjs` needs internet access. 41shots is in beta, so its DOM ids (`#importBtn`, `#importbox`,
  `#bodycolor`, `#guides`, `#scene`) can change and break the script.
- A cyan-highlighted layer in a render is the editor's selection, not a design bug.

## Known inconsistencies (do not "fix" these silently)

- `catalog-sheets.mjs` has a stale hard-coded path (`/c/Development/motortown-decal-tool/...`). Fix the
  path before you run it.
- Older designs use preview prefixes like `jul`/`final`; newer ones use `v1`/`r2`/`v3b`. Each design's
  README names its final prefix.

## Finishing a design task

Report to the user: the base paint (hex + RGB), the layer count n/30, the JSON path and a short summary of
the motifs, plus which knowledge files you updated. Follow "Keeping knowledge current".

## Keeping knowledge current (mandatory)

Agents in this repo have no memory between sessions. **What you don't write down is lost.** Before you
end any task, go through this list and update the files that apply in the same change:

| What happened | Update |
|---|---|
| Measured or corrected any coordinate | `decals/reference/<Vehicle>/COORDINATES.md` + the vehicle's section in `SKILL.md` |
| Mapped a new vehicle (fully or partly) | **Vehicle registry** row + `SKILL.md` section + `CALS` in `gridview.py` (if full) |
| A vehicle's status changed (partial → full) or a new calib/design exists for it | **Vehicle registry** row |
| New design or revision | Design index row (+ the "Designs" column in the registry) |
| Learned a general technique, formula or decal quirk | `SKILL.md` → "Technique lessons" (or "Useful decal keys") |
| Found that something in SKILL.md is wrong | Fix it in `SKILL.md`. Don't add a contradicting note elsewhere |
| Changed the workflow, a tool or the environment | This file (`AGENTS.md`) + `decals/README.md` if the tool list changed |

Rules for writing knowledge:
- **One home per fact.** Numbers go in COORDINATES.md / SKILL.md; this file only maps where things are.
  Link instead of copying.
- Write the lesson as a rule plus its reason, with numbers: "Front (yaw 180) leaks ~340 cm back → put front
  layers last and keep them within ±135", not "front was tricky".
- Mark the source and date of measurements ("measured with calib3, Dec. 2026"), and mark guesses as
  *unverified*.
- Keep `SKILL.md` short enough to read in one pass. Move long per-vehicle tables into COORDINATES.md and
  leave a short summary in SKILL.md.
- When you finish, tell the user which knowledge files you updated.

