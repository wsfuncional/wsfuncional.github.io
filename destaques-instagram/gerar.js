// Gera todos os PNGs: node gerar.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/artes.html');await p.evaluate(()=>document.fonts.ready);
for(const id of await p.$$eval('.s',e=>e.map(x=>x.id)))await p.locator('#'+id).screenshot({path:`${__dirname}/${id}.png`});
await b.close()})();
