// Usage: node shot.mjs <design.json> [outPrefix] [bodyColorHex]
//   -> outPrefix_{Left,Right,Front,Back,Top}.png + outPrefix_page.png
import { chromium } from 'playwright';
import fs from 'fs';
const [,, file, out='shot', body] = process.argv;
const b = await chromium.launch({channel:'chromium', args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage']});
const p = await b.newPage({viewport:{width:2400,height:1400}});
p.setDefaultTimeout(180000);
const hideModals = () => p.evaluate(()=>document.querySelectorAll('#modal,[id*=news]').forEach(e=>{if(e.id!=='newsBtn')e.hidden=true}));
await p.goto('https://41shots.cc/livery/',{waitUntil:'networkidle'});
await p.waitForTimeout(3000);
await hideModals();
await p.click('#importBtn');
await p.fill('#importbox', fs.readFileSync(file,'utf8'));
await p.click('#importbtn');
await p.waitForTimeout(8000);
await hideModals();
if (body) await p.evaluate(c=>{const i=document.getElementById('bodycolor'); i.value=c; i.dispatchEvent(new Event('input',{bubbles:true})); i.dispatchEvent(new Event('change',{bubbles:true}));}, body);
await p.evaluate(()=>{const g=document.getElementById('guides'); if(g?.checked) g.click();});
// Remove selection/hover (otherwise the layer under the mouse pointer is drawn cyan in the screenshots)
const unhover = async () => { await p.mouse.move(2, 2); await p.keyboard.press('Escape'); };
await unhover();
await p.waitForTimeout(1500);
await p.screenshot({path:`${out}_page.png`});
const msg = await p.evaluate(()=>document.body.innerText.match(/Imported[^\n]*/)?.[0]);
console.log(msg);
for (const v of ['Left','Right','Front','Back','Top']) {
  await hideModals();
  await p.evaluate(v=>[...document.querySelectorAll('button')].find(x=>x.innerText.trim()===v)?.click(), v);
  await unhover();
  await p.waitForTimeout(2500);
  await p.locator('#scene').screenshot({path:`${out}_${v}.png`});
}
await b.close();
