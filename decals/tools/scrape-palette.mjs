// Usage: node scrape-palette.mjs [outDir]
// Dumps every decal in the 41shots palette (name + thumbnail) per category, plus Words styles.
import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';
const out = process.argv[2] || '../reference/decal_catalog';
fs.mkdirSync(path.join(out, 'thumbs'), { recursive: true });
const b = await chromium.launch({channel:'chromium', args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage']});
const p = await b.newPage({viewport:{width:2400,height:1400}});
await p.goto('https://41shots.cc/livery/',{waitUntil:'networkidle'});
await p.waitForTimeout(5000);
await p.evaluate(()=>document.querySelectorAll('#modal,[id*=news]').forEach(e=>{if(e.id!=='newsBtn')e.hidden=true}));
const cats = await p.evaluate(()=>[...document.querySelectorAll('#catTabs > *')].map(e=>e.innerText.trim()));
console.log('categories', cats);
const catalog = {};
for (let i=0;i<cats.length;i++){
  await p.evaluate(i=>document.querySelectorAll('#catTabs > *')[i].click(), i);
  await p.waitForTimeout(2500);
  const items = await p.evaluate(async ()=>{
    const res=[];
    for (const c of document.querySelectorAll('#palette .cell')){
      const key=c.title.split('\n')[0];
      const img=c.querySelector('img');
      let png=null;
      if(img){ try{
        await img.decode();
        const cv=document.createElement('canvas'); cv.width=img.naturalWidth; cv.height=img.naturalHeight;
        cv.getContext('2d').drawImage(img,0,0); png=cv.toDataURL('image/png').split(',')[1];
      }catch(e){} }
      res.push({key,png,w:img?.naturalWidth,h:img?.naturalHeight});
    }
    return res;
  });
  catalog[cats[i]] = items.map(x=>x.key);
  for (const it of items) if (it.png) fs.writeFileSync(path.join(out,'thumbs',it.key.replace(/[^A-Za-z0-9_.-]/g,'_')+'.png'), Buffer.from(it.png,'base64'));
  console.log(cats[i], items.length, items[0]?.w+'x'+items[0]?.h);
}
// Words tab
await p.evaluate(()=>document.querySelector('[data-tab=words]').click());
await p.waitForTimeout(1000);
const words = await p.evaluate(()=>({styles:[...document.querySelectorAll('#wordStyle option')].map(o=>o.value+'|'+o.textContent)}));
catalog.__wordStyles = words.styles;
fs.writeFileSync(path.join(out,'catalog.json'), JSON.stringify(catalog,null,1));
await b.close();
