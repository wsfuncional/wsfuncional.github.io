// Gera os stories 1080x1920 a partir do carrossel.html: node gerar-stories.js
// Textos ficam entre 250px do topo e 340px da base, livres dos botões do Instagram.
const {chromium}=require('playwright');
const css=`
.s{height:1920px!important;padding-top:260px!important}
ol{top:740px!important;width:345px!important}.nota{bottom:350px!important}
.fone{top:740px!important;height:960px!important}
#s1 h1{font-size:180px}
#s1>img:last-child{top:1070px!important;bottom:auto!important;height:540px!important}
#s2 .fone{right:44px!important;width:580px!important;height:1240px!important}
#s4 .fone{top:700px!important;right:130px!important;width:820px!important}#s4 .fone{height:1700px!important}
#s4>p:last-child{padding:160px 0 350px!important;background:linear-gradient(transparent,#000 30%)!important}
#s6 .sub{margin-bottom:64px!important}#s6 .p{height:200px;margin-bottom:26px}#s6 .p.m{height:270px}
#s7 table{margin-top:64px}#s7 td{padding:38px 0}#s7>.sk{bottom:360px!important}
#s8 ol{top:710px!important;width:912px!important}#s8>.sk{top:1235px!important}
#s8>img{bottom:auto!important;top:262px;left:84px!important}#s8 h2{margin-top:110px}
#s8>p{top:282px;bottom:auto!important}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/carrossel.html');await p.addStyleTag({content:css});await p.evaluate(()=>document.fonts.ready);
for(let i=1;i<=8;i++)await p.locator('#s'+i).screenshot({path:`${__dirname}/stories/story-${i}.png`});
await b.close()})();
