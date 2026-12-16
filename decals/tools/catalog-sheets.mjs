import sharp from 'sharp';
import fs from 'fs';
const dir='/c/Development/motortown-decal-tool/decals/reference/decal_catalog';
const cat=JSON.parse(fs.readFileSync(dir+'/catalog.json'));
const safe=k=>k.replace(/[^A-Za-z0-9_.-]/g,'_');
const S=140, L=30, COLS=8;
fs.mkdirSync(dir+'/sheets',{recursive:true});
const seen=new Set();
for (const [name,keys] of Object.entries(cat)){
  if(name.startsWith('__')) continue;
  const rows=Math.ceil(keys.length/COLS);
  const comps=[];
  for(let i=0;i<keys.length;i++){
    const x=(i%COLS)*(S+10)+5, y=Math.floor(i/COLS)*(S+L+10)+5;
    const buf=await sharp(`${dir}/thumbs/${safe(keys[i])}.png`).resize(S,S,{fit:'contain',background:{r:0,g:0,b:0,alpha:0}}).png().toBuffer();
    comps.push({input:buf,left:x,top:y});
    const short=keys[i].replace(/^(Recycling_Recycle_|Pointer_01_Pointer|GeomShape_0|Ambulance_01_Ambulance_)/,'$1'.slice(0,0)+'').slice(-22);
    const svg=`<svg width="${S}" height="${L}"><text x="2" y="12" font-size="11" fill="#ddd" font-family="monospace">${short.replace(/&/g,'&amp;')}</text></svg>`;
    comps.push({input:Buffer.from(svg),left:x,top:y+S});
  }
  const W=COLS*(S+10)+10,H=rows*(S+L+10)+10;
  const file=`${dir}/sheets/${safe(name.replace(/ \(\d+\)/,''))}.png`;
  await sharp({create:{width:W,height:H,channels:3,background:'#5a5a64'}}).composite(comps).png().toFile(file);
  console.log(file);
}
// shrink thumbs
for(const f of fs.readdirSync(dir+'/thumbs')){
  const p=dir+'/thumbs/'+f;
  const b=await sharp(p).resize(128,128,{fit:'inside'}).png({compressionLevel:9}).toBuffer();
  fs.writeFileSync(p,b);
}
