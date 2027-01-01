// node gerar.js <trilha.wav> [reels,s3,s2,s1] : gera o Reels (18,7 s), a capa e os 3 stories (15 s), 1080x1920 a 30 fps
const {chromium}=require('playwright'),{execFileSync:x}=require('child_process'),fs=require('fs'),os=require('os');
const T=fs.mkdtempSync(os.tmpdir()+'/ws-'),V=[['reels',560,'reels-desculpas'],['s3',450,'story-quarta-3-dias'],['s2',450,'story-quinta-2-dias'],['s1',450,'story-sexta-amanha']].filter(v=>!process.argv[3]||process.argv[3].split(',').includes(v[0]));
const J=V.flatMap(([c,n])=>[...Array(n).keys()].map(f=>[c,f]));let k=0;
(async()=>{const b=await chromium.launch();await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/cenas.html');await p.evaluate(()=>prep());
 while(k<J.length){const j=J[k++];await p.evaluate(a=>quadro(...a),j);await p.screenshot({type:'jpeg',quality:95,path:`${T}/${j[0]}-${String(j[1]).padStart(4,0)}.jpg`})}}));await b.close();
 const e='-vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart'.split(' ');
 for(const[c,,n]of V){const r=c=='reels';x('ffmpeg',['-v','error','-y','-framerate','30','-i',`${T}/${c}-%04d.jpg`,...(r?['-i',process.argv[2],'-af','volume=-1dB,alimiter=limit=0.8:level=0,aresample=48000','-c:a','aac','-b:a','256k','-shortest']:[]),...e,`${__dirname}/${n}.mp4`])}
 if(V[0][0]=='reels')fs.copyFileSync(`${T}/reels-0079.jpg`,__dirname+'/capa-reels.jpg');fs.rmSync(T,{recursive:true})})();
