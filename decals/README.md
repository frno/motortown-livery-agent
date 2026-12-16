# Decals

Finished MotorTown liveries, one folder per design, plus tools for previewing them.

```
decals/
├── tools/                     # Headless preview via the 41shots livery editor
│   ├── package.json
│   └── shot.mjs
└── <vehicle>_<theme>/         # One design per folder
    ├── generate.py            # Source: generates the JSON
    ├── <name>.json            # Finished decal code (paste into the game)
    ├── preview/               # Screenshots from 41shots
    └── README.md              # Base paint, contents and notes
```

## Setup

Requires Node 20+ and Python 3.

```bash
cd decals/tools
npm install --no-bin-links        # --no-bin-links is needed on Windows mounts without symlink support
npx playwright install chromium   # if Chromium is not already installed
node preflight.mjs                # checks everything; prints READY or the fix for each failed check
```

## Decal catalog

`reference/decal_catalog/` contains every decal from the 41shots palette (keys, thumbnails, contact sheets)
and a table of the word decals. The game has no letters, only whole words. See `reference/decal_catalog/README.md`.

## Workflow

1. Generate the JSON:
   ```bash
   cd decals/<design>
   python generate.py
   ```
2. Preview it in the [41shots livery editor](https://41shots.cc/livery/). The command takes five
   orthographic screenshots (Left/Right/Front/Back/Top) and one 3D screenshot:
   ```bash
   node ../tools/shot.mjs <name>.json preview/<prefix> '#8c0a14'
   ```
   The third argument is the body colour used in the preview. Use the same colour as the base paint
   in the game, otherwise decals such as gold disappear against the default yellow paint.
3. Adjust `generate.py` and repeat until it looks right.
4. In the game: paint the vehicle with the base paint, open the decal editor in the workshop and paste
   the contents of `<name>.json`.

## Analysis tools (text-based)

For checking a render without looking at the image (useful for agents):

- `tools/render.ps1 <dir> <json> <prefix> <#body>`: runs `shot.mjs` in the background and writes `<prefix>.done` when finished.
- `tools/mcp_shot.mjs <json> <prefix> <#body>`: for agents with Playwright MCP instead of the npm package. Writes a `.mcp.js` file to run with the MCP `browser_run_code_unsafe` tool. See "Rendering via Playwright MCP" in `/AGENTS.md`.
- `tools/render_queue.ps1 <dir> <#body> a.json:prefA b.json:prefB ...`: runs several renders one after another in the background and writes `queue.done` when all are finished.
- `tools/validate.py [file.json ...]`: checks JSON against `decal.schema.json`, the 30-layer limit and that every `decalKey` is in the catalog. With no arguments it checks every design and calibration JSON.
- `tools/gridview.py <image> left|right|front|back|top --palette "c=#00d6e6,..." [--vehicle Golima_Semi]`: shows the screenshot as a colour grid in decal coordinates (cm). Defaults to the Atlas calibration.
- `tools/fitstripes.py <image> cols|rows red=-600 green=-500 ...`: finds coloured calibration stripes and computes px per cm and the origin.
- `tools/measure.py`, `tools/blobs.py`: show where a colour ends up (in pixels).
- `tools/coverage.py <calib_prefix> <design_prefix>`: finds holes in a fully covering livery by comparing against the calibration render where everything is painted (render the design with a dark preview colour).
- `tools/thumbs_ascii.py "<glob>" [--stats]`: shows decal thumbnails as ASCII art, or shape statistics.

## Limitations

- Max **30 layers** per vehicle.
- Layers later in the list are drawn **on top**.
- `shot.mjs` uses the 41shots website and requires internet access. The site is in beta, so DOM ids may change.
