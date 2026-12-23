// node render.js [fps] -> all-innovation-except.mp4 (needs playwright, ffmpeg, python3 + numpy)
const {chromium}=require('playwright'),{execFile,execFileSync}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
const FPS=+(process.argv[2]||60),WORKERS=os.cpus().length,OUT=path.join(__dirname,'all-innovation-except.mp4');
(async()=>{
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'innov-')),b=await chromium.launch();
  const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{throw e});await p.goto('file://'+path.join(__dirname,'scene.html'));await p.evaluate(()=>window.ready);return p};
  const audio=new Promise((ok,no)=>execFile('python3',[path.join(__dirname,'audio.py'),`${tmp}/a.wav`],e=>e?no(e):ok()));
  const total=Math.round(await (await open()).evaluate(()=>DUR)*FPS);let next=0;
  await Promise.all(Array.from({length:WORKERS},async()=>{const p=await open();for(let i;(i=next++)<total;){
    await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${tmp}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:97})}}));
  await b.close();
  await audio;
  execFileSync('ffmpeg',['-v','error','-y','-framerate',FPS,'-i',`${tmp}/%05d.jpg`,'-i',`${tmp}/a.wav`,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-t',String(total/FPS),'-movflags','+faststart',OUT],{stdio:'inherit'});
  fs.rmSync(tmp,{recursive:true});console.log(OUT,total,'frames');
})();
