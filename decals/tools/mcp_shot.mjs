// Builds a code file for the Playwright MCP tool `browser_run_code_unsafe` (filename parameter).
// Use it when the npm package/shot.mjs is unavailable but your agent has Playwright MCP enabled.
// The MCP sandbox cannot read files (no import/require), so the design JSON is embedded in the code.
//
// Usage: node mcp_shot.mjs <design.json> <outPrefix> <#body>   (paths absolute or relative to cwd)
//   -> writes <outPrefix>.mcp.js and prints its absolute path.
// Then call browser_run_code_unsafe with filename=<that path>. It saves the same files as shot.mjs:
//   <outPrefix>_page.png + _Left/_Right/_Front/_Back/_Top.png
// Node only (no playwright needed). Keep the flow in sync with shot.mjs.
import fs from 'fs';
import path from 'path';

const [,, file, out, body = ''] = process.argv;
if (!file || !out) {
  console.error('usage: node mcp_shot.mjs <design.json> <outPrefix> <#body>');
  process.exit(2);
}
const json = fs.readFileSync(file, 'utf8').trim();
JSON.parse(json); // fail early on invalid JSON
const prefix = path.resolve(out).replace(/\\/g, '/');

const code = `async (page) => {
  const DESIGN = ${JSON.stringify(json)};
  const OUT = ${JSON.stringify(prefix)};
  const BODY = ${JSON.stringify(body)};
  page.setDefaultTimeout(180000);
  await page.setViewportSize({ width: 2400, height: 1400 });
  const hideModals = () => page.evaluate(() => document.querySelectorAll('#modal,[id*=news]').forEach(e => { if (e.id !== 'newsBtn') e.hidden = true; }));
  const unhover = async () => { await page.mouse.move(2, 2); await page.keyboard.press('Escape'); };
  await page.goto('https://41shots.cc/livery/', { waitUntil: 'networkidle' });
  await page.waitForTimeout(3000);
  await hideModals();
  await page.click('#importBtn');
  await page.fill('#importbox', DESIGN);
  await page.click('#importbtn');
  await page.waitForTimeout(8000);
  await hideModals();
  if (BODY) await page.evaluate(c => { const i = document.getElementById('bodycolor'); i.value = c; i.dispatchEvent(new Event('input', { bubbles: true })); i.dispatchEvent(new Event('change', { bubbles: true })); }, BODY);
  await page.evaluate(() => { const g = document.getElementById('guides'); if (g?.checked) g.click(); });
  await unhover();
  await page.waitForTimeout(1500);
  await page.screenshot({ path: OUT + '_page.png' });
  const msg = await page.evaluate(() => document.body.innerText.match(/Imported[^\\n]*/)?.[0]);
  for (const v of ['Left', 'Right', 'Front', 'Back', 'Top']) {
    await hideModals();
    await page.evaluate(v => [...document.querySelectorAll('button')].find(x => x.innerText.trim() === v)?.click(), v);
    await unhover();
    await page.waitForTimeout(2500);
    await page.locator('#scene').screenshot({ path: OUT + '_' + v + '.png' });
  }
  return (msg || 'no import message') + ' -> ' + OUT + '_*.png';
}
`;
const dest = path.resolve(out + '.mcp.js');
fs.mkdirSync(path.dirname(dest), { recursive: true });
fs.writeFileSync(dest, code);
console.log(dest);
