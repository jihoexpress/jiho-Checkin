// ตัวจับภาพ: เปิดหน้า three.js ใน Chromium (WebGL/SwiftShader) แล้วส่งเฟรม JPEG ออกทาง stdout (ยาว 4 ไบต์ + ข้อมูล)
const {chromium}=require('playwright'); const http=require('http'), fs=require('fs'), path=require('path');
const ROOT=__dirname, THREE_DIR=process.env.THREE_DIR||'/tmp/claude-0/s/151178711689/scratchpad/three/node_modules/three/build';
const srv=http.createServer((q,r)=>{ let u=decodeURIComponent(q.url.split('?')[0]); let f=u.startsWith('/three/')?path.join(THREE_DIR,u.slice(7)):path.join(ROOT,u==='/'?'index.html':u);
  fs.readFile(f,(e,b)=>{ if(e){r.writeHead(404);r.end();return;} r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.json')?'application/json':'text/html'}); r.end(b); }); });
(async()=>{ await new Promise(ok=>srv.listen(0,ok)); const port=srv.address().port;
  const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const pg=await br.newPage({viewport:{width:1080,height:1920}}); pg.on('console',m=>process.stderr.write('[page] '+m.text()+'\n')); pg.on('pageerror',e=>process.stderr.write('[err] '+e+'\n'));
  await pg.goto(`http://localhost:${port}/index.html`); await pg.waitForFunction('window.READY===true',null,{timeout:120000});
  const a=process.argv.slice(2);
  if(a[0]==='stills'){ for(const fi of a[2].split(',').map(Number)){ const d=await pg.evaluate(f=>window.renderFrame(f),fi); if(d) fs.writeFileSync(path.join(a[1],`f${fi}.jpg`),Buffer.from(d.split(',')[1],'base64')); } }
  else { const f0=+a[0], f1=+a[1];
    for(let fi=f0;fi<f1;fi++){ const d=await pg.evaluate(f=>window.renderFrame(f),fi); const b=d?Buffer.from(d.split(',')[1],'base64'):Buffer.alloc(0); const h=Buffer.alloc(4); h.writeUInt32LE(b.length);
      if(!process.stdout.write(Buffer.concat([h,b]))) await new Promise(ok=>process.stdout.once('drain',ok)); } }
  await br.close(); srv.close(); })().catch(e=>{process.stderr.write(String(e.stack||e)+'\n'); process.exit(1);});
