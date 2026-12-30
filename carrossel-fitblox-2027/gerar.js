// Gera os PNGs 1080x1350: node gerar.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/carrossel.html');await p.evaluate(()=>document.fonts.ready);
for(let i=1;i<=8;i++)await p.locator('#s'+i).screenshot({path:`${__dirname}/slide-${i}.png`});
await b.close()})();
