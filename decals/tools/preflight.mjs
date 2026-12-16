// Preflight: checks that everything needed to render and analyse liveries is available.
// Usage: cd decals/tools && node preflight.mjs        (exit code 0 = ready, 1 = something is missing)
// Run it before design/calibration work. Every failed check prints the command that fixes it.
import { spawnSync } from 'child_process';
import fs from 'fs';

const results = [];
const check = (name, ok, fix = '', detail = '') => results.push({ name, ok, fix, detail });

// 1) Node 20+
const major = Number(process.versions.node.split('.')[0]);
check('Node 20+', major >= 20, 'Install Node 20 or newer', `v${process.versions.node}`);

// 2) playwright npm package (used by shot.mjs / scrape-palette.mjs)
let chromium = null;
try {
  ({ chromium } = await import('playwright'));
  check('playwright npm package', true, '', 'importable');
} catch {
  check('playwright npm package', false, 'cd decals/tools && npm install --no-bin-links');
}

// 3) Chromium browser for that playwright version, and that it launches with the flags shot.mjs uses
if (chromium) {
  const exe = chromium.executablePath();
  const present = fs.existsSync(exe);
  check('Chromium installed', present, 'cd decals/tools && npx playwright install chromium', exe);
  if (present) {
    try {
      const b = await chromium.launch({ channel: 'chromium', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--disable-dev-shm-usage'] });
      await b.close();
      check('Chromium launches', true, '', 'channel chromium + swiftshader');
    } catch (e) {
      check('Chromium launches', false, 'cd decals/tools && npx playwright install chromium', String(e.message).split('\n')[0]);
    }
  }
}

// 4) Python with numpy + Pillow (analysis tools). On this machine `python` has them; `python3` may not.
const py = spawnSync('python', ['-c', 'import numpy, PIL, sys; print(sys.version.split()[0])'], { encoding: 'utf8' });
check('python + numpy + Pillow', py.status === 0, 'python -m pip install numpy pillow  (use `python`, not `python3`)',
  py.status === 0 ? `python ${py.stdout.trim()}` : (py.stderr || py.error?.message || '').trim().split('\n').pop());

// 5) 41shots reachable (shot.mjs renders in the online editor)
try {
  const r = await fetch('https://41shots.cc/livery/', { method: 'GET', signal: AbortSignal.timeout(15000) });
  check('41shots.cc reachable', r.ok, 'Needs internet access to https://41shots.cc/livery/', `HTTP ${r.status}`);
} catch (e) {
  check('41shots.cc reachable', false, 'Needs internet access to https://41shots.cc/livery/', e.message);
}

for (const r of results) {
  console.log(`${r.ok ? 'OK  ' : 'FAIL'}  ${r.name}${r.detail ? `  (${r.detail})` : ''}${r.ok ? '' : `\n      fix: ${r.fix}`}`);
}
const failed = results.filter(r => !r.ok).length;
console.log(failed ? `\n${failed} check(s) failed. Fix them before rendering.` : '\nREADY: rendering and analysis tools are available.');
process.exit(failed ? 1 : 0);
