// Gera os 9 vídeos do carrossel (1080x1350, 30 fps, 6 s).
// Uso: node gerar.js <pasta com os vídeos originais o1.mp4 a o7.mp4>
// Para refazer só alguns: node gerar.js <pasta> 4,6
// Slides do app: slides-app.html, quadro a quadro. Demais: vídeos originais com a barra de progresso refeita para 9.
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path'),fs=require('fs'),os=require('os');
const ORIG=path.resolve(process.argv[2]),SO=(process.argv[3]||'1,2,3,4,5,6,7,8,9').split(',').map(n=>n-1),FIM=[
 {o:1,n:'ate-quando'},{o:3,n:'uma-turma'},{s:'s1',n:'tem-app'},{s:'s2',n:'ranking'},{s:'s3',n:'pix'},
 {o:5,n:'planos'},{o:4,n:'onde-e-quando'},{o:6,n:'primeiro-treino'},{o:7,n:'comenta-2027'}];
const ENC='-c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an'.split(' ');
const ff=a=>{const p=spawn('ffmpeg',['-v','error','-y',...a],{stdio:['pipe','inherit','inherit']});p.fim=new Promise((k,e)=>p.on('close',c=>c?e(Error('ffmpeg '+c)):k()));return p};
(async()=>{const b=await chromium.launch(),tmp=fs.mkdtempSync(path.join(os.tmpdir(),'ws-'));
await Promise.all([0,1,2].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1350}});
 await p.goto('file://'+__dirname+'/slides-app.html');await p.evaluate(()=>document.fonts.ready);
 for(const i of SO.filter((_,k)=>k%3==w)){const x=FIM[i],out=`${__dirname}/${i+1}-${x.n}.mp4`;await p.evaluate(n=>dots(n),i+1);
  if(x.o){const d=`${tmp}/d${i}.png`;await p.evaluate(()=>{document.querySelectorAll('.s').forEach(s=>s.style.display='none');fl.style.opacity=0;document.body.style.background='transparent'});
   await p.screenshot({path:d,omitBackground:true});
   await ff(['-i',`${ORIG}/o${x.o}.mp4`,'-i',d,'-filter_complex','[0]delogo=x=404:y=146:w=272:h=25[a];[1]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[d];[a][d]overlay=format=yuv420',...ENC,out]).fim;continue}
  const e=ff(['-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv',...ENC,out]);
  for(let f=0;f<180;f++){await p.evaluate(([s,f])=>new Promise(k=>{quadro(s,f);requestAnimationFrame(()=>requestAnimationFrame(k))}),[x.s,f]);
   const j=await p.screenshot({type:'jpeg',quality:98});if(!e.stdin.write(j))await new Promise(k=>e.stdin.once('drain',k))}
  e.stdin.end();await e.fim}}));
await b.close();fs.rmSync(tmp,{recursive:true})})();
