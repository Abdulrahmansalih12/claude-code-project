// node render.js stills | node render.js all
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const FPS=30,DUR=15,out=process.argv[3];fs.mkdirSync(out,{recursive:true});
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,q.url==='/'?'index.html':path.normalize(q.url));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,f.endsWith('html')?{'content-type':'text/html'}:{});r.end(d)})}).listen(0);
const b=await chromium.launch();const fr=process.argv[2]==='all'?[...Array(FPS*DUR).keys()]:[0,1.4,3.4,5.05,6.6,7.7,9.95,11.2,11.75,14].map(t=>Math.round(t*FPS));
await Promise.all([0,1,2].map(async k=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exitCode=1});await p.goto('http://localhost:'+s.address().port);await p.evaluate(()=>window.ready);
for(let i=k;i<fr.length;i+=3){const d=await p.evaluate(t=>window.frame(t),fr[i]/FPS);fs.writeFileSync(`${out}/${String(fr[i]).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));
await b.close();s.close()})();
