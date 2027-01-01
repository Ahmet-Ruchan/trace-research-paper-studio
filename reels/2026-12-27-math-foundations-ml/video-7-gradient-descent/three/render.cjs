// node render.cjs <çıktı.mp4> <t0> <t1> [fps] [dpr] | node render.cjs --at 38,42 <klasör>
// three.js: THREE_DIR (npm i three) içindeki build klasörü. Kareler 1080x760, videoda y = 400'e oturur.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const LIB=process.env.THREE_DIR,a=process.argv.slice(2);
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0];const f=u.startsWith('/three/')?path.join(LIB,path.basename(u)):path.join(__dirname,'scene.html');
 r.setHeader('content-type',u.endsWith('.js')?'text/javascript':'text/html; charset=utf-8');fs.createReadStream(f).pipe(r)});
async function page(b,dpr){const p=await b.newPage({viewport:{width:1080,height:760},deviceScaleFactor:dpr});p.on('pageerror',e=>console.error('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.error(m.text())});
 await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction('window.ready===true',null,{timeout:30000});return p}
(async()=>{await new Promise(r=>srv.listen(0,'127.0.0.1',r));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 if(a[0]==='--at'){const p=await page(b,1);if(process.env.INFO)console.log(JSON.stringify(await p.evaluate(()=>info())));for(const t of a[1].split(',')){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:path.join(a[2],`t${t.padStart(5,'0')}.png`)})}}
 else{const[out,t0,t1]=[a[0],+a[1],+a[2]],fps=+(a[3]||30),dpr=+(a[4]||1.5),n=Math.round((t1-t0)*fps),J=4,pages=await Promise.all([...Array(J)].map(()=>page(b,dpr)));
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','png','-i','-','-vf','scale=1080:760:flags=lanczos,format=gbrp,pad=1080:1920:0:400:0xFBF8F1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],{stdio:['pipe','inherit','inherit']});
  const buf=new Map();let next=0,w=0;const shot=async p=>{for(;;){const i=next++;if(i>=n)return;await p.evaluate(t=>draw(t),t0+i/fps);buf.set(i,await p.screenshot({type:'png'}));while(buf.has(w)){const d=buf.get(w);buf.delete(w++);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}}};
  // yazma sırası tek elden: kareler w sayacıyla sırayla akar
  await Promise.all(pages.map(shot));while(buf.has(w)){ff.stdin.write(buf.get(w));buf.delete(w++)}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(out,w,'/',n)}
 await b.close();srv.close()})();
